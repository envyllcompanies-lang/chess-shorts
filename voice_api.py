"""python3 voice_api.py CHAR  -> auto/take_CHAR.wav, one free request for the whole batch. Needs GEMINI_API_KEY in the environment."""
import os,sys,json,base64,wave,re,urllib.request,time
VOICE=dict(pawn='Puck',knight='Fenrir',bishop='Neno',rook='Algenib',queen='Gacrux',king='Orus')
STYLE=dict(pawn='Tiny furious man, high energy, fast but clear, goes from sweet to outraged.',knight='Street hustler selling something, fast, friendly, grinning, clear.',bishop='Smooth talking Southern preacher in his fifties, soft velvety baritone, warm and tempting.',rook='Grumpy veteran in his seventies, very deep gravelly bass, dry and tired.',queen='Glamorous bored queen in her fifties, low smoky dry voice, never raises it. Quiet menace on check, cold delight on checkmate.',king='Dramatic royal king, grand voice that cracks into panic.')
END=' Easy to follow, natural pace. Each sentence is its own line with a clear one second pause after it.'
def take(c,model=os.environ.get('TTS_MODEL','gemini-3.8-flash-tts')):
    t=open(f'auto/batch_{c}.txt').read();q=dict(contents=[dict(parts=[dict(text=STYLE[c]+END+'\nSay:\n'+t)])],generationConfig=dict(responseModalities=['AUDIO'],speechConfig=dict(voiceConfig=dict(prebuiltVoiceConfig=dict(voiceName=VOICE[c])))))
    r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',json.dumps(q).encode(),{'Content-Type':'application/json','x-goog-api-key':os.environ['GEMINI_API_KEY']})
    d=json.load(urllib.request.urlopen(r,timeout=600))['candidates'][0]['content']['parts'][0]['inlineData'];sr=int((re.search(r'rate=(\d+)',d['mimeType']) or [0,24000])[1]);w=wave.open(f'auto/take_{c}.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes(base64.b64decode(d['data']));w.close()
if __name__=='__main__':take(sys.argv[1])
