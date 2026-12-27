import cv2,glob,os,sys
A='/home/claude/ast/out/fin_';D='/home/claude/new-channels/art/fintech/'
for p in glob.glob(A+'*_t.png'):
    n=os.path.basename(p)[4:-6];f=A+n+'.png';full=os.path.exists(f) and os.path.exists(A+n+'_d.png') and '--test' not in sys.argv
    s=A+n if full else A+n+'_t';cv2.imwrite(D+n+'.jpg',cv2.imread(s+'.png'),[1,93])
    q=cv2.imread(s+'_d.png',0)
    if q is not None:cv2.imwrite(D+n+'_d.png',cv2.resize(q,(640,360),interpolation=cv2.INTER_AREA))
    print(n,'full' if full else 'test',end=' ')
