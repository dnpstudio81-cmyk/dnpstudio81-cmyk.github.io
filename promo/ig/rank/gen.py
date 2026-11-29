import datetime,hashlib,os,sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/dnpstudio81-cmyk.github.io/'
W,H=1080,1350
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';FM='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc';FBo='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
f=lambda s,p=FB:ImageFont.truetype(p,s,index=1)
NICK=["쑥쑥이","넝쿨이","해랑이","초롱이","뫼돌이","포근이","단단이","반짝이","너울이","방울이"]
WHO=["새싹 나무 정령","꽃덩굴 정령","태양 정령","등불 정령","바위산 정령","정원 흙 정령","강철 정령","보석 정령","바다 정령","이슬 정령"]
FILES=["01_gapmok","02_eulmok","03_byeonghwa","04_jeonghwa","05_muto","06_gito","07_gyeonggeum","08_singeum","09_imsu","10_gyesu"]
IM=[Image.open(R+f'img/{x}.webp').convert('RGB') for x in FILES]
STK="갑을병정무기경신임계";BRK="자축인묘진사오미신유술해"
BG=(33,28,21);CARD=(250,244,230);INK=(40,33,24);GOLD=(232,190,92);RED=(194,58,43);SUB=(120,105,85)
def tg(s,d):
    es,ed=s//2,d//2;same=(s%2)==(d%2);r=(ed-es)%5
    return [('비견','겁재'),('식신','상관'),('편재','정재'),('편관','정관'),('편인','정인')][r][0 if same else 1]
GODS=['비견','겁재','식신','상관','편재','정재','편관','정관','편인','정인']
# 요일별 주제: (제목, 점수표, 한줄 문장 10개(십성 순서), 행운 포인트)
T={
0:('일·출근운',[70,55,80,60,75,82,62,92,72,88],
 ['혼자 밀고 나가면 오늘 할 일이 시원하게 끝나요.','누가 내 몫을 가져가지 않게 결과물에 이름을 남겨요.','손에 익은 일부터 하면 속도가 붙는 날이에요.','아이디어는 좋지만 말투는 한 번 다듬고 보내요.','여러 일을 동시에 굴리기 좋은 날, 우선순위만 정해요.','꼼꼼함이 인정받는 날. 숫자 하나까지 챙겨요.','갑자기 일이 몰려도 당황하지 말고 하나씩.','윗사람 눈에 띄는 날. 보고는 오전에 끝내요.','혼자 정리하는 시간이 생산성을 올려 줘요.','도움받기 좋은 날. 모르는 건 바로 물어봐요.'],
 ['미지근한 물 한 잔','오전 첫 30분','포스트잇','점심 산책','체크리스트']),
1:('연락운',[72,58,85,90,70,66,55,64,60,80],
 ['먼저 연락해도 손해 없는 날이에요.','답장이 늦어도 서운해하지 마요. 상대도 바빠요.','가벼운 안부 한 줄이 오래 이어지는 대화가 돼요.','하고 싶던 말을 꺼내기 좋은 날. 다만 짧게.','오랜만에 연락 오는 사람이 있을 수 있어요.','약속 잡는 연락이 잘 풀리는 날이에요.','말이 엇갈리기 쉬워요. 중요한 건 글로 남겨요.','예의 바른 연락이 좋은 인상을 남겨요.','읽고 답을 미루게 되는 날. 짧게라도 답해요.','먼저 챙겨 주는 연락이 돌아오는 날이에요.'],
 ['저녁 9시','짧은 이모티콘','음성 메시지','오래된 사진 한 장','안부 한 줄']),
2:('금전운',[60,45,78,70,88,92,58,75,62,80],
 ['큰 지출보다 작게 모으기 좋은 날이에요.','충동구매 주의. 장바구니에 하루 묵혀요.','먹는 데 쓰는 돈이 기분값을 하는 날이에요.','재주가 돈이 되는 날. 부업 아이디어를 메모해요.','생각지 못한 돈이 들어올 수 있어요.','가계부를 쓰면 새는 돈이 보이는 날이에요.','급한 지출이 생길 수 있어요. 비상금 확인.','고정비 정리하기 딱 좋은 날이에요.','돈 공부하기 좋은 날. 한 가지만 알아봐요.','누군가 밥을 사 줄 수 있는 날이에요.'],
 ['노란 지갑','동전 저금통','영수증 정리','현금 만 원','적금 앱']),
3:('인간관계운',[85,62,80,66,72,70,55,75,60,82],
 ['동료가 든든한 날. 같이 하면 더 잘돼요.','경쟁심이 올라오는 날. 비교는 잠시 내려놔요.','분위기 메이커가 되는 날이에요.','농담이 세게 들릴 수 있어요. 한 번 더 생각하고.','새로운 사람과 인연이 닿기 좋은 날이에요.','오래된 친구가 힘이 되는 날이에요.','불편한 사람과 마주칠 수 있어요. 거리 두기.','예의를 지키면 신뢰가 쌓이는 날이에요.','혼자 있고 싶은 날. 무리해서 어울리지 않아도 돼요.','도와주는 사람이 나타나는 날이에요.'],
 ['따뜻한 커피','먼저 건네는 인사','공용 간식','칭찬 한마디','단톡방 이모티콘']),
4:('연애운',[62,55,88,82,80,85,70,78,58,75],
 ['혼자만의 시간도 매력이 되는 날이에요.','질투가 올라오면 산책부터 하고 말해요.','편안한 데이트가 설렘으로 바뀌는 날이에요.','솔직한 고백이 통하는 날이에요.','새로운 만남의 기운이 강한 날이에요.','조용히 챙겨 준 마음이 전해지는 날이에요.','밀당은 오늘 쉬어요. 직진이 답이에요.','진지한 대화가 관계를 깊게 해요.','생각이 많아지는 날. 표현을 아끼지 마요.','받는 사랑이 많은 날. 고맙다고 말해요.'],
 ['분홍색 소품','달달한 디저트','향수 한 방울','손편지','야경 산책']),
5:('나들이운',[78,65,90,85,82,72,60,70,68,75],
 ['혼자 떠나는 짧은 산책이 최고의 충전이에요.','사람 많은 곳은 피하고 조용한 데로 가요.','맛집 탐방 운이 터지는 날이에요.','새로운 동네를 걸어 보면 영감이 와요.','즉흥 여행이 잘 풀리는 날이에요.','미리 예약한 곳이 기대 이상인 날이에요.','이동이 길어지면 지쳐요. 가까운 데로.','전시나 공연처럼 정돈된 곳이 좋아요.','카페에서 책 한 권이 딱 맞는 날이에요.','가족이나 오랜 친구와 함께라면 더 좋아요.'],
 ['물가 산책로','처음 가 보는 카페','필름 카메라','편한 운동화','시장 구경']),
6:('쉼·회복운',[70,60,85,62,66,78,55,72,90,92],
 ['내 페이스대로 쉬면 금방 회복돼요.','약속을 줄이고 나를 먼저 챙겨요.','맛있는 한 끼가 최고의 보약이에요.','머릿속이 바빠요. 휴대폰을 잠시 내려놔요.','쉬는 날에도 일이 생각나요. 메모만 하고 덮어요.','집 정리가 마음 정리가 되는 날이에요.','피곤이 몰려오는 날. 일찍 자요.','다음 주 계획을 가볍게 세우면 편해져요.','늦잠도 괜찮은 날. 푹 자는 게 이득이에요.','누군가에게 기대도 되는 날이에요.'],
 ['따뜻한 차','낮잠 20분','반신욕','좋아하는 노래','이불 빨래'])}
DOW="월화수목금토일"
def day_pillar(d):
    n=(d-datetime.date(2000,1,1)).days;return (4+n)%10,(6+n)%12
def rank(d):
    ds,db=day_pillar(d);th=T[d.weekday()];sc=[]
    for s in range(10):
        g=tg(s,ds);base=th[1][GODS.index(g)]
        j=int(hashlib.md5(f'{d}{s}'.encode()).hexdigest()[:4],16)%9-4
        sc.append((base+j,s,g))
    sc.sort(key=lambda x:(-x[0],x[1]))
    out=[];prev=100
    for i,(v,s,g) in enumerate(sc):
        v=min(99,max(41,v),prev-1);prev=v;out.append((i+1,s,g,v))
    return out,th,(ds,db)
def rr(im,box,r,fill,outline=None,w=0):
    ImageDraw.Draw(im).rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def ctext(d,y,t,ft,fill,x0=0,x1=W):
    w=d.textlength(t,font=ft);d.text((x0+(x1-x0-w)/2,y),t,font=ft,fill=fill)
def paste_round(im,src,box,r):
    x,y,s=box;c=src.resize((s,s),Image.LANCZOS);m=Image.new('L',(s,s),0);ImageDraw.Draw(m).rounded_rectangle([0,0,s,s],r,fill=255);im.paste(c,(x,y),m)
def wrap(d,t,ft,maxw):
    out,cur=[], ''
    for ch in t:
        if d.textlength(cur+ch,font=ft)>maxw:
            k=cur.rfind(' ');
            if k>0:out.append(cur[:k]);cur=cur[k+1:]+ch
            else:out.append(cur);cur=ch
        else:cur+=ch
    if cur:out.append(cur)
    return out
def base(d,dt,th):
    im=Image.new('RGB',(W,H),BG);g=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(g).ellipse([-200,-300,W+200,700],fill=GOLD+(40,));im.paste(Image.alpha_composite(im.convert('RGBA'),g.filter(ImageFilter.GaussianBlur(120))).convert('RGB'))
    dr=ImageDraw.Draw(im)
    dr.text((60,52),'운빨카드',font=f(34),fill=GOLD)
    t=f'{dt.month}월 {dt.day}일 {DOW[dt.weekday()]}요일';dr.text((W-60-dr.textlength(t,font=f(30,FBo)),56),t,font=f(30,FBo),fill=(235,225,205))
    return im,dr
def cover(dt,R_,th,dp):
    im,d=base(None,dt,th);top=R_[0]
    ctext(d,150,f'정령별 {th[0]}',f(92),(255,255,255))
    ctext(d,268,f'오늘의 일진 · {STK[dp[0]]}{BRK[dp[1]]}일',f(34,FBo),(210,195,170))
    s=560;x=(W-s)//2;y=360
    sh=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle([x,y+24,x+s,y+s+24],60,fill=(0,0,0,170));im.paste(Image.alpha_composite(im.convert('RGBA'),sh.filter(ImageFilter.GaussianBlur(26))).convert('RGB'));d=ImageDraw.Draw(im)
    paste_round(im,IM[top[1]],(x,y,s),60);d.rounded_rectangle([x,y,x+s,y+s],60,outline=GOLD,width=6)
    rr(im,(x-30,y-34,x+250,y+40),36,RED);d.text((x-4,y-30),'오늘의 1위',font=f(46),fill=(255,255,255))
    ctext(d,960,NICK[top[1]],f(96),GOLD)
    ctext(d,1080,WHO[top[1]],f(40,FBo),(235,225,205))
    rr(im,(200,1170,W-200,1268),49,CARD);ctext(d,1186,'내 정령은 몇 위? 넘겨 봐 →',f(46),INK)
    return im
def slide(dt,th,items,page):
    im,d=base(None,dt,th);ctext(d,120,f'정령별 {th[0]}',f(54),(255,255,255))
    y=230
    for (rk,s,g,v) in items:
        bx=(60,y,W-60,y+500);rr(im,bx,40,CARD);d=ImageDraw.Draw(im)
        paste_round(im,IM[s],(100,y+40,300),36)
        rr(im,(440,y+48,440+150,y+120),36,RED if rk<=3 else INK);ctext(d,y+52,f'{rk}위',f(48),(255,255,255),440,590)
        d.text((610,y+50),f'{v}점',font=f(48),fill=GOLD if rk<=3 else SUB)
        d.text((440,y+140),NICK[s],font=f(72),fill=INK);d.text((440,y+238),WHO[s],font=f(34,FBo),fill=SUB)
        line=th[2][GODS.index(g)];fl=f(40,FBo);ls=wrap(d,line,fl,W-120-80)
        for i,l in enumerate(ls[:2]):d.text((100,y+360+i*56),l,font=fl,fill=INK)
        y+=540
    ctext(d,1290,f'{page}/5 · 운빨카드',f(28,FBo),(170,155,130))
    return im
def last(dt,th):
    im,d=base(None,dt,th)
    ctext(d,170,'내 정령을 모른다면?',f(84),(255,255,255))
    ctext(d,290,'생일만 넣으면 10초면 나와요',f(46,FBo),GOLD)
    cs=200;gap=24;x0=(W-4*cs-3*gap)//2
    for i in range(10):
        r,c=divmod(i,4) if i<8 else (2,i-8+1)
        paste_round(im,IM[i],(x0+c*(cs+gap),420+r*(cs+gap),cs),cs//6)
    rr(im,(140,1140,W-140,1260),60,GOLD);ctext(d,1162,'프로필 링크 → unppal.com',f(52),INK)
    ctext(d,1290,'카드 뽑기 · 기본 사주 · 오늘의 운세 무료',f(28,FBo),(200,185,160))
    return im
def make(dt,out):
    R_,th,dp=rank(dt);os.makedirs(out,exist_ok=True);files=[]
    ims=[cover(dt,R_,th,dp)]+[slide(dt,th,[R_[9-2*k],R_[8-2*k]],k+1) for k in range(5)]+[last(dt,th)]
    for i,im in enumerate(ims):
        p=f'{out}/{i+1}.jpg';im.save(p,quality=86,optimize=True);files.append(p)
    return R_,th,dp
TAG={'일·출근운':'#직장운 #출근','연락운':'#연락운 #썸','금전운':'#금전운 #재물운','인간관계운':'#인간관계 #대인운','연애운':'#연애운 #연애','나들이운':'#주말운세 #나들이','쉼·회복운':'#일요일 #힐링'}
def caption(dt,R_,th):
    top=R_[0][1]
    return (f"{dt.month}월 {dt.day}일 {DOW[dt.weekday()]}요일, 정령별 {th[0]} 🏆\n오늘의 1위는 {NICK[top]}!\n\n"
            f"넘겨서 내 정령 순위 확인하고, 몇 위였는지 댓글로 알려 줘 👇\n"
            f"내 정령을 모르면 프로필 링크에서 생일만 넣어 봐. 10초면 나와.\n\n"
            f"#오늘의운세 {TAG[th[0]]} #사주 #운빨카드")
if __name__=='__main__' and sys.argv[1]=='month':
    import json;cap={}
    for k in range(31):
        dt=datetime.date(2026,12,1)+datetime.timedelta(days=k);R_,th,dp=make(dt,f'{sys.argv[2]}/{dt}');cap[str(dt)]={'theme':th[0],'top':NICK[R_[0][1]],'caption':caption(dt,R_,th)}
    json.dump(cap,open(f'{sys.argv[2]}/captions.json','w'),ensure_ascii=False,indent=1);print('done',len(cap))
elif __name__=='__main__':
    dt=datetime.date.fromisoformat(sys.argv[1]);R_,th,dp=make(dt,sys.argv[2]);print(th[0],[(r,NICK[s],g,v) for r,s,g,v in R_])
