"""check_video.py <file> <long|short>: the big faults a machine can see: length, no sound, long silence, black or frozen picture. Prints nothing when all is well."""
import re,subprocess,sys
def fault(f,kind='long'):
    p=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height:format=duration','-of','default=nw=1',f],capture_output=True,text=True).stdout;m=re.search(r'duration=([\d.]+)',p);d=float(m[1]) if m else 0
    if 'codec_type=audio' not in p or 'codec_type=video' not in p:return 'சத்தம் இல்ல படம் இல்ல'
    a,b=(150,1080) if kind=='long' else (30,120)
    if not a<=d<=b:return f'நீளம் சரியில்ல ({d:.0f} seconds)'
    w,h=map(int,re.findall(r'(?:width|height)=(\d+)',p)[:2])
    if (w>h)!=(kind=='long'):return 'படத்தோட அளவு தப்பு'
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vf','fps=2,scale=320:-2,blackdetect=d=3:pix_th=0.06,freezedetect=n=0.0005:d=25','-af','silencedetect=n=-45dB:d=6,volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    v=re.search(r'mean_volume: (-?[\d.]+)',e)
    if not v or float(v[1])<-32:return 'சத்தம் ரொம்ப கம்மி'
    if [x for x in re.findall(r'silence_duration: ([\d.]+)',e) if float(x)>6]:return 'நடுவுல நீளமா சத்தம் இல்ல'
    if 'black_start' in e:return 'நடுவுல கருப்பு திரை'
    if 'freeze_start' in e:return 'படம் 25 seconds-க்கு மேல அசையாம நிக்குது'
    return ''
if __name__=='__main__':r=fault(*sys.argv[1:3]);print(r);sys.exit(bool(r))
