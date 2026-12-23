import ctypes as C
import sys
import time
from pathlib import Path
from math import sin, cos, pi
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

W,H = 960,540
rng = np.random.default_rng(42)
flakes = rng.random((260,3))
gold, mint, red = '#ffce55','#71ffdb','#ed2447'
fontfile = 'C:/Windows/Fonts/arialbd.ttf' if sys.platform=='win32' else 'DejaVuSans-Bold.ttf'
big,small = [ImageFont.truetype(fontfile,n) for n in (54,23)]
sky = Image.fromarray(np.linspace([7,9,38],[42,92,155],H).astype('uint8')[:,None,:].repeat(W,1))
stars = ImageDraw.Draw(sky)
for x,y,z in flakes:
    stars.ellipse((x*W,y*H,x*W+2*z,y*H+2*z),fill='white')

def render(frame,mode,t):
    if not mode or t>=11:
        return frame
    u=min(1,max(0,(t-3)/2.3))
    out=Image.blend(frame,sky,u)
    if u:
        w=max(1,int(W*(1-u*u)))
        h=max(1,int(H*(1-u*u)))
        if u<1:
            out=sky.copy()
            tile=frame.resize((w,h))
            out.paste(tile,((W-w)//2,int((H-h)*(.12 if mode==2 else .5)-u**3*H)))
    d=ImageDraw.Draw(out)
    def dot(x,y,r,c):
        d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def label(a,b):
        d.text((480,205),a,font=big,anchor='mm',fill=gold,stroke_width=3,stroke_fill='#151638')
        d.text((480,264),b,font=small,anchor='mm',fill='white',stroke_width=2,stroke_fill='#151638')
    if mode==1:
        if t>5:
            dot(805,95,51,'#fff6ce')
            for i in range(3):
                d.ellipse((-330+i*470,390+i*26,830+i*470,800),fill=['#98bbeb','#cfe6ff','white'][i])
            for i,x in enumerate([45,130,220,748,865,940]):
                y=405+i*12
                for j in range(3):
                    a=68-j*13
                    b=y-j*48
                    d.polygon([(x-a,b),(x,b-109),(x+a,b)],fill='#085963')
                    d.polygon([(x-a*.51,b-56),(x,b-109),(x+a*.51,b-56)],fill='white')
                    for k in range(5):
                        dot(x+(k-2)*a*.31,b-20+7*sin(k),4,[red,gold,mint][(k+j+int(t*2))%3])
                dot(x,y-209,8,gold)
            label('NORTH POLE','Reassigned to the cookie quality team')
        x=int(-410+((t%5.35)/5.35)*1550)
        y=int(105+32*sin(t*3)+(230 if t>=5.35 else 0))
        for i in range(60):
            dot(x-i*3,y+22+sin(i*4+t*7)*i*.48,1+i%3,gold)
        d.line([(x,y+8),(x+307,y-9)],gold,3)
        for i in range(2):
            a=x+173+107*i
            b=y+10*sin(t*8+i)
            for k in [-1,1]:
                d.line([(a+k*15,b),(a+k*(19+10*sin(t*9)),b+28)],'#713b28',7)
                d.line([(a+25,b-30),(a+25+k*12,b-52),(a+25+k*19,b-56)],gold,4)
            d.ellipse((a-30,b-16,a+30,b+15),fill='#b96a31')
            dot(a+26,b-22,18,'#d58b46')
            dot(a+32,b-26,3,'black')
            dot(a+45,b-19,6,red)
            dot(a+18,b-6,5,gold)
        dot(x+55,y-12,32,red)
        dot(x+55,y-44,23,'white')
        dot(x+55,y-49,17,'#ffb889')
        for k in (-6,6):
            dot(x+55+k,y-52,2,'black')
        dot(x+55,y-33,13,'white')
        d.polygon([(x+32,y-62),(x+77,y-62),(x+21,y-90)],fill=red)
        dot(x+21,y-90,7,'white')
        d.rounded_rectangle((x,y-8,x+108,y+25),14,fill=red,outline=gold,width=4)
        d.line([(x,y+32),(x+105,y+32),(x+119,y+21)],gold,5)
        for a,b,z in flakes:
            dot((a*W+22*sin(t+b*10))%W,(b*H+t*(28+95*z))%H,1+2*z,'white')
    elif mode==2:
        x=480+340*cos(min(t,3)*pi/6) if t<3 else 480+25*sin(t*3)
        y=73+12*sin(t*4)
        if 1<t<5.4:
            ImageDraw.Draw(out,'RGBA').polygon([(x-48,y),(x+48,y),(850,H),(110,H)],fill=(64,255,190,92))
            for i in range(15):
                dot(x+sin(i*13)*124,H-(t*211+i*77)%H,4,mint)
        dot(x,y-14,48,'#70c8ec')
        dot(x,y-17,32,mint)
        for k in [-1,1]:
            dot(x+k*13,y-22,7,'#19143c')
        d.ellipse((x-118,y-8,x+118,y+36),fill='#8361db',outline=mint,width=4)
        for i in range(8):
            dot(x-91+i*26,y+14,6,[gold,mint][(i+int(t*6))%2])
        if t>5.3:
            label('BEAMED UP','They also want to know if this could be an email.')
    else:
        if t>5:
            dot(475,860,510,'#48ceff')
            dot(475,876,520,'#1654a1')
            label('IN ORBIT','Excellent view. Questionable Wi-Fi.')
        x=775 if t<5 else 480+310*sin(t*2)
        y=420-510*min(1,t/5)**3 if t<5 else 380+60*cos(t*2)
        for i in range(38):
            dot(x+sin(i*7+t*6)*i*.77,y+45+i*5,18-i*.42,['#ff7825',gold,'white'][i%3])
        d.polygon([(x-50,y+57),(x,y-47),(x+50,y+57)],fill=red)
        d.ellipse((x-29,y-72,x+29,y+45),fill='white')
        dot(x,y-24,19,'#102649')
        dot(x,y-24,13,mint)
        if t<3:
            d.text((x,y-121),str(3-int(t)),font=big,anchor='mm',fill=gold,stroke_width=3,stroke_fill='black')
    return Image.blend(out,frame,max(0,t-10))

if __name__=='__main__' and '--test' in sys.argv:
    for m in (1,2,3):
        for t in (0,2,3.8,5.2,6,9,10.5,11):
            assert render(sky,m,t).size==(W,H)
    sys.exit()

def user_camera(remove):
    """Use only the current user's DirectShow catalog, without replacing existing entries."""
    import winreg as reg
    import cv2
    from cv2_enumerate_cameras import enumerate_cameras
    dll = Path(sys.executable if getattr(sys,'frozen',False) else __file__).resolve().with_name('softcam.dll')
    clsid = '{AEF3B972-5FA5-4647-9571-358EB472BC9E}'
    category = '{860BB310-5D01-11D0-BD3B-00A0C911CE86}'
    base = 'Software\\Classes\\CLSID\\'
    source = base + clsid
    server = source + '\\InprocServer32'
    device = base + category + '\\Instance\\' + clsid
    name = 'Gerson Cam'
    user = reg.HKEY_CURRENT_USER
    def exists(root, path):
        try:
            with reg.OpenKey(root,path):
                return True
        except FileNotFoundError:
            return False
    def visible():
        return any(c.name == name for c in enumerate_cameras(cv2.CAP_DSHOW))
    if remove:
        for path in (device,server,source):
            if exists(user,path):
                with reg.OpenKey(user,path) as key:
                    if reg.QueryValueEx(key,'GersonCamOwner')[0] != str(dll):
                        raise RuntimeError('Registration belongs to another installation.')
        for path in (device,server,source):
            if exists(user,path):
                reg.DeleteKey(user,path)
        return 'Per-user camera entries removed.'
    if not dll.is_file():
        raise FileNotFoundError(str(dll))
    if any(exists(root,p) for root in (reg.HKEY_LOCAL_MACHINE,user) for p in (source,device)):
        raise RuntimeError('Existing Softcam registration found. No changes made.')
    if visible():
        raise RuntimeError('Gerson Cam already exists. No changes made.')
    created = []
    try:
        for path,values in [
            (source,{'':name}),
            (server,{'':str(dll),'ThreadingModel':'Both'}),
            (device,{'FriendlyName':name,'CLSID':clsid})]:
            with reg.CreateKeyEx(user,path,0,reg.KEY_WRITE) as key:
                created.append(path)
                for k,v in dict(values,GersonCamOwner=str(dll)).items():
                    reg.SetValueEx(key,k,0,reg.REG_SZ,v)
        if not visible():
            raise RuntimeError('DirectShow did not list Gerson Cam. Per-user registration unsupported here.')
    except Exception:
        for path in reversed(created):
            reg.DeleteKey(user,path)
        raise
    return 'DirectShow lists Gerson Cam. Start output, restart Teams and check its camera list.'

if __name__ == '__main__' and sys.argv[1:2] in (['--register-user'], ['--unregister-user']):
    from tkinter import messagebox
    try:
        messagebox.showinfo('Gerson Cam',user_camera(sys.argv[1]=='--unregister-user'))
    except Exception as exc:
        messagebox.showerror('Gerson Cam',str(exc))
        sys.exit(1)
    sys.exit()

class Camera:
    def __init__(self):
        folder=Path(sys.executable if getattr(sys,'frozen',False) else __file__).resolve().parent
        self.dll=d=C.CDLL(str(folder/'softcam.dll'))
        d.scCreateCamera.restype=C.c_void_p
        d.scSendFrame.argtypes=[C.c_void_p,C.c_void_p]
        d.scDeleteCamera.argtypes=[C.c_void_p]
        d.scSendFrame.restype=d.scDeleteCamera.restype=None
        self.handle=d.scCreateCamera(W,H,C.c_float(30))
        if not self.handle:
            raise RuntimeError('Softcam is busy or unavailable')
    def send(self,img):
        data=np.ascontiguousarray(np.asarray(img)[:,:,::-1])
        self.dll.scSendFrame(self.handle,data.ctypes.data)
    def close(self):
        self.dll.scDeleteCamera(self.handle)

def main():
    import tkinter as tk
    from tkinter import messagebox
    from PIL import ImageTk
    root=tk.Tk()
    root.title('Gerson Cam')
    root.configure(bg='#10152a')
    preview=tk.Label(root,bd=0)
    preview.pack()
    status=tk.Label(root,bg='#10152a',fg=mint,pady=10)
    status.pack()
    cap=cam=None
    mode=0
    start=0
    def select(i):
        nonlocal mode,start
        mode,start=i,time.monotonic()
    def toggle():
        nonlocal cam
        try:
            if cam:
                cam.close()
                cam=None
            else:
                cam=Camera()
            switch.config(text='Stop output' if cam else 'Start output')
        except Exception as e:
            messagebox.showerror('Camera output',str(e))
    for i,name in enumerate(['Live','North Pole','UFO','Orbit']):
        tk.Button(root,text=f'{i}   {name}',command=lambda i=i:select(i),bg='#263254',fg='white',padx=18,pady=9,bd=0).pack(side='left',padx=6,pady=12)
        root.bind(str(i),lambda e,i=i:select(i))
    switch=tk.Button(root,text='Start output',command=toggle,bg=mint,padx=18,pady=9,bd=0)
    switch.pack(side='right',padx=12)
    demo='--demo' in sys.argv
    try:
        if not demo:
            import cv2
            cap=cv2.VideoCapture(int(sys.argv[1]) if len(sys.argv)>1 else 0,cv2.CAP_DSHOW)
            cap.set(3,1280)
            cap.set(4,720)
        def tick():
            now=time.monotonic()
            if demo:
                frame=Image.new('RGB',(W,H),'#293458')
                ImageDraw.Draw(frame).text((480,270),'CAMERA PREVIEW',font=small,anchor='mm',fill='white')
            else:
                ok,bgr=cap.read()
                if not ok:
                    messagebox.showerror('Webcam','Cannot read camera. Close other camera apps or try another index.')
                    root.destroy()
                    return
                frame=ImageOps.fit(Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)),(W,H))
            img=render(frame,mode,now-start)
            if cam:
                cam.send(img)
            status.config(text=('OUTPUT ON' if cam else 'Preview only')+('   /   Demo' if demo else '')+'   /   0 returns to live')
            preview.image=ImageTk.PhotoImage(img.resize((800,450)))
            preview.configure(image=preview.image)
            root.after(max(1,33-int(1000*(time.monotonic()-now))),tick)
        root.after(0,tick)
        root.mainloop()
    finally:
        if cap is not None:
            cap.release()
        if cam:
            cam.close()

if __name__=='__main__':
    main()
