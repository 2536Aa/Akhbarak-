from flask import Flask,request,redirect
import base64
app=Flask(__name__)
contacts={};msgs={};channels=[];state={}
S="<meta name='viewport' content='width=device-width,initial-scale=1'>"
B="background:#0A1428;color:white;font-family:sans-serif;margin:0"
TOP="position:fixed;top:0;left:0;right:0;background:#12233F;padding:16px 18px;display:flex;justify-content:space-between;align-items:center;font-size:21px;font-weight:bold;z-index:9"
NAV="position:fixed;bottom:0;left:0;right:0;background:#12233F;display:flex;justify-content:space-around;padding:10px 0;z-index:9"
NAVS=[('💬','دردشات','/chats'),('🔄','تحديثات','/updates'),('🏘️','مجتمعات','/communities'),('📞','مكالمات','/calls')]
def avatar(sz=55):
    if state.get('pic'): return "<img src='"+state['pic']+"' style='width:"+str(sz)+"px;height:"+str(sz)+"px;border-radius:50%;object-fit:cover'>"
    return "<div style='width:"+str(sz)+"px;height:"+str(sz)+"px;background:#1E3A5F;border-radius:50%;text-align:center;line-height:"+str(sz)+"px;font-size:"+str(sz//2)+"px'>👤</div>"
def page(title,body,active=''):
    mn="<span style='position:relative'><span onclick=\"var m=document.getElementById('menu');m.style.display=m.style.display=='block'?'none':'block'\" style='cursor:pointer;font-size:26px'>⋮</span>"
    mn+="<div id='menu' style='display:none;position:absolute;left:0;top:38px;background:#162B4A;border-radius:14px;width:240px;box-shadow:0 4px 20px black;padding:8px 0;font-size:16px;font-weight:normal;z-index:99'>"
    for u,t in [('/new_group','مجموعة جديدة'),('/broadcast','رسالة جماعية جديدة'),('/devices','الأجهزة المرتبطة'),('/starred','الرسائل المميزة بنجمة'),('/payments','المدفوعات'),('/settings','الإعدادات')]:
        mn+="<a href='"+u+"' style='display:block;color:white;text-decoration:none;padding:14px 18px'>"+t+"</a>"
    mn+="</div></span>"
    back='' if active else "<span onclick='history.back()' style='cursor:pointer'>→</span> &nbsp;"
    h="<html><head>"+S+"</head><body style='"+B+";direction:rtl'>"
    h+="<div style='"+TOP+"'><span>"+back+title+"</span>"+mn+"</div>"
    h+="<div style='padding-top:75px;padding-bottom:85px'>"+body+"</div>"
    if active:
        h+="<div style='"+NAV+"'>"
        for ic,lb,u in NAVS:
            c='#2196F3' if lb==active else '#90A4AE'
            h+="<a href='"+u+"' style='color:"+c+";text-decoration:none;text-align:center'>"+ic+"<br><small>"+lb+"</small></a>"
        h+="</div>"
    return h+"</body></html>"
def save_pic():
    f=request.files.get('pic')
    if f and f.filename:
        state['pic']="data:"+f.mimetype+";base64,"+base64.b64encode(f.read()).decode()
@app.route('/')
def home():
    h="<html><head>"+S+"</head><body style='"+B+";text-align:center;padding:20px'>"
    h+="<h1 style='font-size:70px'>💬💬</h1><h1>Akhbarak</h1><p>ادخل رقم تلفونك</p><p>السودان +249</p>"
    h+="<input placeholder='9xxxxxxxx' style='padding:16px;width:100%;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    h+="<a href='/verify' style='display:block;background:#2196F3;color:white;padding:16px;border-radius:12px;text-decoration:none'>التالي</a></body></html>"
    return h
@app.route('/verify')
def verify():
    h="<html><head>"+S+"</head><body style='"+B+";text-align:center;padding:20px'>"
    h+="<h2>اكتب الكود</h2><p>للتجربة الكود هو 123456</p>"
    h+="<input placeholder='------' style='padding:16px;width:100%;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    h+="<a href='/profile' style='display:block;background:#2196F3;color:white;padding:16px;border-radius:12px;text-decoration:none'>تأكيد</a></body></html>"
    return h
@app.route('/profile',methods=['GET','POST'])
def profile():
    if request.method=='POST':
        save_pic();state['الاسم']=request.form.get('myname','');state['الحالة']=request.form.get('status','');return redirect('/chats')
    h="<html><head>"+S+"</head><body style='"+B+";text-align:center;padding:20px;direction:rtl'><h2>معلوماتك</h2>"
    h+="<form method='post' enctype='multipart/form-data'><label for='pic' style='cursor:pointer'><div id='prev'>"+avatar(100)+"</div><p style='color:#2196F3'>📷 اضغط لاختيار صورة</p></label>"
    h+="<input id='pic' name='pic' type='file' accept='image/*' style='display:none' onchange=\"var r=new FileReader();r.onload=function(e){document.getElementById('prev').innerHTML='<img src='+e.target.result+' style=width:100px;height:100px;border-radius:50%;object-fit:cover>'};r.readAsDataURL(this.files[0])\">"
    h+="<input name='myname' placeholder='اكتب اسمك...' style='padding:16px;width:100%;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    h+="<input name='status' placeholder='اكتب حالتك...' style='padding:14px;width:100%;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    h+="<button style='width:100%;background:#2196F3;color:white;padding:16px;border:none;border-radius:12px'>ابدأ استخدام Akhbarak</button></form></body></html>"
    return h
@app.route('/pin')
def pin():
    n=request.args.get('name','');state['pin_'+n]=not state.get('pin_'+n);return redirect('/chats')
@app.route('/delchat')
def delchat():
    n=request.args.get('name','');contacts.pop(n,None);msgs.pop(n,None);return redirect('/chats')
@app.route('/archivechat')
def archivechat():
    n=request.args.get('name','');state['arch_'+n]=True;return redirect('/chats')
@app.route('/fav')
def fav():
    n=request.args.get('name','');state['fav_'+n]=not state.get('fav_'+n);return redirect('/chats?f=المفضلة')
@app.route('/unread')
def unread():
    n=request.args.get('name','');state['unread_'+n]=not state.get('unread_'+n);return redirect('/chats')
@app.route('/chats')
def chats():
    q=request.args.get('q','');f=request.args.get('f','الكل')
    bar="<div id='selbar' style='display:none;position:fixed;top:0;left:0;right:0;background:#12233F;padding:16px 18px;z-index:99;justify-content:space-between;align-items:center;font-size:22px'>"
    bar+="<span><span onclick=\"document.getElementById('selbar').style.display='none'\" style='cursor:pointer'>→</span> &nbsp;1</span>"
    bar+="<span style='display:flex;gap:22px'><a id='b_pin' href='#' style='text-decoration:none'>📌</a><a id='b_del' href='#' style='text-decoration:none'>🗑️</a><a id='b_mute' href='#' style='text-decoration:none'>🔔</a><a id='b_arch' href='#' style='text-decoration:none'>📥</a>"
    bar+="<span style='position:relative'><span onclick=\"var m=document.getElementById('selmenu');m.style.display=m.style.display=='block'?'none':'block'\" style='cursor:pointer'>⋮</span>"
    bar+="<span id='selmenu' style='display:none;position:absolute;left:0;top:38px;background:#162B4A;border-radius:14px;width:240px;box-shadow:0 4px 20px black;padding:8px 0;font-size:16px;z-index:99'>"
    for bid,t in [('b_fav','إضافة إلى المفضلة'),('b_unread','وضع علامة كغير مقروءة'),('b_block','حظر'),('b_clear','مسح الدردشة')]:
        bar+="<a id='"+bid+"' href='#' style='display:block;color:white;text-decoration:none;padding:14px 18px'>"+t+"</a>"
    bar+="</span></span></span></div>"
    bar+="<script>var timer;function lp(n){timer=setTimeout(function(){var e=encodeURIComponent(n);"
    bar+="document.getElementById('b_pin').href='/pin?name='+e;document.getElementById('b_del').href='/delchat?name='+e;"
    bar+="document.getElementById('b_mute').href='/mute?name='+e;document.getElementById('b_arch').href='/archivechat?name='+e;"
    bar+="document.getElementById('b_fav').href='/fav?name='+e;document.getElementById('b_unread').href='/unread?name='+e;"
    bar+="document.getElementById('b_block').href='/block?name='+e;document.getElementById('b_clear').href='/clear?name='+e;"
    bar+="document.getElementById('selbar').style.display='flex'},500)}function lpc(){clearTimeout(timer)}</script>"
    body=bar+"<form style='padding:12px'><input name='q' value='"+q+"' placeholder='🔍 بحث' style='width:100%;padding:14px;border-radius:25px;border:none;background:#162B4A;color:white;box-sizing:border-box'></form>"
    body+="<div style='padding:0 12px 10px;display:flex;gap:8px;overflow-x:auto'>"
    for t in ['الكل','غير مقروءة','المجموعات','المفضلة']:
        bg='#1565C0' if t==f else '#162B4A'
        body+="<a href='/chats?f="+t+"' style='background:"+bg+";color:white;padding:8px 16px;border-radius:20px;text-decoration:none;white-space:nowrap'>"+t+"</a>"
    body+="<a href='/opt?t=إنشاء قائمة جديدة' style='background:#162B4A;color:white;padding:8px 14px;border-radius:20px;text-decoration:none'>+</a></div>"
    body+="<a href='/archived' style='display:block;padding:14px 18px;color:white;text-decoration:none'>📦 &nbsp; مؤرشفة</a>"
    items=sorted(contacts.items(),key=lambda x:not state.get('pin_'+x[0]))
    found=False
    for n,last in items:
        if state.get('arch_'+n): continue
        if q and q not in n: continue
        is_group=('مجموعة' in n) or (n in state.get('communities',[]))
        if f=='المجموعات' and not is_group: continue
        if f=='المفضلة' and not state.get('fav_'+n): continue
        if f=='غير مقروءة' and not state.get('unread_'+n): continue
        found=True
        marks=(' 📌' if state.get('pin_'+n) else '')+(' 🔇' if state.get('mute_'+n) else '')+(' ⭐' if state.get('fav_'+n) else '')
        ic='👥' if is_group else '👤'
        body+="<a href='/chat_new?name="+n+"' ontouchstart=\"lp('"+n+"')\" ontouchend='lpc()' oncontextmenu=\"lp('"+n+"');return false\" style='display:flex;gap:14px;padding:14px 18px;color:white;text-decoration:none;-webkit-user-select:none;user-select:none'>"
        body+="<div style='width:55px;height:55px;background:#1E3A5F;border-radius:50%;text-align:center;line-height:55px;font-size:26px'>"+ic+"</div>"
        body+="<div style='flex:1'><b style='font-size:18px'>"+n+marks+"</b><br><span style='color:#90A4AE'>✓✓ "+last+"</span></div>"
        body+="<span style='color:#90A4AE;font-size:12px'>الآن</span></a>"
    if not found:
        msgs2={'الكل':'ليس لديك دردشات','غير مقروءة':'لا توجد دردشات غير مقروءة','المجموعات':'لا توجد مجموعات بعد','المفضلة':'لا توجد دردشات مفضلة بعد'}
        body+="<div style='text-align:center;padding:50px 20px;color:#90A4AE'><h3>"+msgs2.get(f,'')+"</h3></div>"
    body+="<a href='/new' style='position:fixed;bottom:90px;left:18px;background:#2196F3;color:white;width:58px;height:58px;border-radius:18px;text-align:center;line-height:58px;font-size:28px;text-decoration:none'>💬</a>"
    return page('Akhbarak',body,'دردشات')
@app.route('/archived')
def archived():
    body=''
    for n in contacts:
        if state.get('arch_'+n):
            body+="<a href='/chat_new?name="+n+"' style='display:block;color:white;text-decoration:none;padding:16px 18px'>👤 "+n+"</a>"
    return page('مؤرشفة',body or "<p style='text-align:center;color:#90A4AE;padding:40px'>لا توجد دردشات مؤرشفة</p>")
@app.route('/starred')
def starred(): return page('مميزة بنجمة',"<div style='text-align:center;padding:50px 20px'><div style='font-size:60px'>⭐</div><p style='color:#90A4AE'>لا توجد رسائل مميزة بنجمة</p></div>")
@app.route('/broadcast')
def broadcast():
    body="<div style='padding:20px'><p style='color:#90A4AE'>اختر جهات الاتصال</p>"
    for n in contacts:
        body+="<div style='display:flex;gap:14px;padding:14px 0'><div style='width:50px;height:50px;background:#1E3A5F;border-radius:50%;text-align:center;line-height:50px'>👤</div><b style='flex:1'>"+n+"</b><span>⚪</span></div>"
    if not contacts: body+="<p>لا توجد جهات اتصال بعد</p>"
    body+="<br><a href='/chats' style='display:block;text-align:center;background:#2196F3;color:white;padding:16px;border-radius:25px;text-decoration:none'>إنشاء</a></div>"
    return page('رسالة جماعية',body)
@app.route('/new')
def new():
    body="<div style='padding:20px'>"
    body+="<a href='/new_group' style='display:block;color:white;text-decoration:none;padding:16px 0'>👥 &nbsp; مجموعة جديدة</a>"
    body+="<a href='/communities' style='display:block;color:white;text-decoration:none;padding:16px 0'>🏘️ &nbsp; مجتمع جديد</a><br>"
    for i,p in [('fname','الاسم الأول'),('lname','اسم العائلة')]:
        body+="<input id='"+i+"' placeholder='"+p+"' style='width:100%;padding:18px;border:1px solid #35507A;border-radius:12px;background:transparent;color:white;box-sizing:border-box'><br><br>"
    body+="<input placeholder='9xxxxxxxx رقم الهاتف' style='width:100%;padding:18px;border:1px solid #35507A;border-radius:12px;background:transparent;color:white;box-sizing:border-box'><br><br>"
    body+="<button onclick=\"var n=document.getElementById('fname').value+' '+document.getElementById('lname').value;if(n.trim()=='')n='جهة جديدة';window.location='/chat_new?name='+encodeURIComponent(n.trim())\" style='width:100%;background:#2196F3;color:white;padding:18px;border:none;border-radius:30px;font-size:18px'>حفظ</button></div>"
    return page('جهة اتصال جديدة',body)
@app.route('/new_group')
def new_group():
    body="<div style='padding:20px;text-align:center'><div style='width:90px;height:90px;background:#1E3A5F;border-radius:50%;margin:10px auto;line-height:90px;font-size:40px'>👥</div>"
    body+="<input id='g' placeholder='اسم المجموعة...' style='width:100%;padding:16px;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    body+="<button onclick=\"var n=document.getElementById('g').value||'مجموعة جديدة';window.location='/chat_new?name='+encodeURIComponent(n)\" style='width:100%;background:#2196F3;color:white;padding:16px;border:none;border-radius:12px'>إنشاء المجموعة</button></div>"
    return page('مجموعة جديدة',body)
@app.route('/chat_new')
def chat_new():
    name=request.args.get('name','دردشة');txt=request.args.get('msg','')
    if name not in msgs: msgs[name]=[]
    if txt: msgs[name].append(txt);contacts[name]=txt
    bubbles="<div style='text-align:center'><span style='background:#162B4A;color:#FFD279;padding:8px 14px;border-radius:10px;font-size:12px'>🔒 الرسائل مشفرة من طرف إلى طرف</span></div><br>"
    for m in msgs[name]:
        mm=("<img src='"+m[4:]+"' style='max-width:220px;border-radius:10px'>" if m.startswith('IMG:') else m)
        bubbles+="<div style='background:#1565C0;color:white;padding:10px 14px;border-radius:10px 0 10px 10px;margin:6px 12px 6px auto;width:fit-content;max-width:75%'>"+mm+" <span style='font-size:11px;color:#BBDEFB'>الآن ✓✓</span></div>"
        bubbles+="<div style='background:#4E342E;color:#EFEBE9;padding:10px 14px;border-radius:0 10px 10px 10px;margin:6px auto 6px 12px;width:fit-content;max-width:75%'>تمام، وصلت 👍 <span style='font-size:11px;color:#BCAAA4'>الآن</span></div>"
    if not msgs[name]: bubbles+="<div style='text-align:center;color:#90A4AE'>ابدأ الدردشة...</div>"
    mn="<span style='position:relative'><a href='/call?name="+name+"&type=video' style='color:white;text-decoration:none'>📹</a> &nbsp;<a href='/call?name="+name+"&type=voice' style='color:white;text-decoration:none'>📞</a> &nbsp;"
    mn+="<span onclick=\"var m=document.getElementById('menu');m.style.display=m.style.display=='block'?'none':'block'\" style='cursor:pointer;font-size:24px'>⋮</span>"
    mn+="<div id='menu' style='display:none;position:absolute;left:0;top:38px;background:#162B4A;border-radius:14px;width:230px;box-shadow:0 4px 20px black;padding:8px 0;font-size:16px;font-weight:normal;z-index:99'>"
    for u,t,c in [('/contact?name='+name,'عرض جهة الاتصال','white'),('/mute?name='+name,'كتم الإشعارات','white'),('/opt?t=خلفية الدردشة','خلفية الدردشة','white'),('/starred','الرسائل المميزة بنجمة','white'),('/clear?name='+name,'مسح الدردشة','white'),('/block?name='+name,'حظر','red')]:
        mn+="<a href='"+u+"' style='display:block;color:"+c+";text-decoration:none;padding:14px 18px'>"+t+"</a>"
    mn+="</div></span>"
    h="<html><head>"+S+"</head><body style='"+B+";direction:rtl'>"
    h+="<div style='"+TOP+"'><span><span onclick='history.back()' style='cursor:pointer'>→</span> 👤 <a href='/contact?name="+name+"' style='color:white;text-decoration:none'>"+name+"</a><br><small style='font-size:12px;font-weight:normal;color:#90A4AE'>&nbsp;&nbsp;&nbsp;متصل الآن</small></span>"+mn+"</div>"
    h+="<div style='padding:95px 5px 90px'>"+bubbles+"</div>"
    h+="<form style='position:fixed;bottom:0;left:0;right:0;padding:10px;display:flex;gap:8px'><input type='hidden' name='name' value='"+name+"'>"
    h+="<div style='flex:1;background:#162B4A;border-radius:25px;display:flex;align-items:center;padding:0 12px'><span>😊</span><input name='msg' placeholder='الرسالة' style='flex:1;padding:14px;border:none;background:transparent;color:white;outline:none'><span>📎 📷</span></div>"
    h+="<button style='background:#2196F3;color:white;border:none;width:50px;height:50px;border-radius:50%'>➤</button></form></body></html>"
    return h
@app.route('/contact')
def contact():
    n=request.args.get('name','')
    mute='إلغاء الكتم' if state.get('mute_'+n) else 'كتم الإشعارات'
    block='إلغاء الحظر' if state.get('block_'+n) else 'حظر'
    body="<div style='text-align:center;padding:25px'><div style='width:110px;height:110px;background:#1E3A5F;border-radius:50%;margin:auto;line-height:110px;font-size:55px'>👤</div><h2>"+n+"</h2><p style='color:#90A4AE'>+249 9xx xxx xxx</p>"
    body+="<div style='display:flex;gap:12px;margin:20px 0'>"
    for ic,lb,u in [('📞','صوت','/call?name='+n),('📹','فيديو','/call?name='+n),('🔍','بحث','/chat_new?name='+n),('🔔','كتم','/mute?name='+n)]:
        body+="<a href='"+u+"' style='flex:1;background:#162B4A;color:white;text-decoration:none;padding:16px 0;border-radius:16px'>"+ic+"<br>"+lb+"</a>"
    body+="</div></div>"
    for ic,t,u,c in [('💬','رسالة','/chat_new?name='+n,'white'),('ℹ️','الحالة','/profile','white'),('🔕',mute,'/mute?name='+n,'white'),('⏳','الرسائل المؤقتة','/opt?t=الرسائل المؤقتة','white'),('🔒','التشفير','/opt?t=التشفير','white'),('⭐','الرسائل المميزة بنجمة','/starred','white'),('🚫',block,'/block?name='+n,'red'),('👎','الإبلاغ عن جهة الاتصال','/opt?t=الإبلاغ','red')]:
        body+="<a href='"+u+"' style='display:block;color:"+c+";text-decoration:none;padding:18px'>"+ic+" &nbsp; "+t+"</a>"
    return page('جهة الاتصال',body)
@app.route('/mute')
def mute():
    n=request.args.get('name','');state['mute_'+n]=not state.get('mute_'+n);return redirect('/chats')
@app.route('/block')
def block():
    n=request.args.get('name','');state['block_'+n]=not state.get('block_'+n);return redirect('/chats')
@app.route('/clear')
def clear():
    n=request.args.get('name','');msgs[n]=[];return redirect('/chat_new?name='+n)
@app.route('/updates')
def updates():
    if request.args.get('status'): state['الحالة']=request.args.get('status')
    body="<div style='padding:18px'><div style='display:flex;justify-content:space-between'><h3>الحالة</h3><a href='/status_new' style='color:#90A4AE;text-decoration:none'>+ إضافة حالة</a></div>"
    body+="<a href='/status_new' style='display:flex;gap:14px;color:white;text-decoration:none;padding:10px 0;align-items:center'>"+avatar(58)
    body+="<div><b>حالتي</b><br><span style='color:#90A4AE'>"+(state.get('الحالة') or 'اضغط لإضافة تحديث الحالة')+"</span></div></a><br>"
    body+="<div style='display:flex;justify-content:space-between'><h3>القنوات</h3><a href='/channels' style='color:#2196F3;text-decoration:none'>استكشاف ←</a></div>"
    for ch in channels:
        body+="<a href='/channel?name="+ch+"' style='display:flex;gap:14px;color:white;text-decoration:none;padding:14px 0'>"
        body+="<div style='width:55px;height:55px;background:#2196F3;border-radius:50%;text-align:center;line-height:55px;font-size:26px'>📢</div>"
        body+="<div style='flex:1'><b>"+ch+"</b><br><span style='color:#90A4AE'>آخر تحديث من القناة</span></div><span style='color:#90A4AE;font-size:12px'>اليوم</span></a>"
    if not channels: body+="<p style='color:#90A4AE'>لا توجد قنوات متابعة بعد</p>"
    return page('التحديثات',body+"</div>",'تحديثات')
@app.route('/status_new')
def status_new():
    body="<div style='text-align:center;padding:30px 20px'><div style='background:#1565C0;border-radius:18px;height:380px;display:flex;align-items:center;justify-content:center'>"
    body+="<form action='/updates' style='width:85%'><input name='status' placeholder='اكتب حالتك...' style='width:100%;background:transparent;border:none;color:white;font-size:26px;text-align:center;outline:none;box-sizing:border-box'></div><br>"
    body+="<button style='background:#2196F3;color:white;border:none;padding:16px 40px;border-radius:30px;font-size:17px'>➤ نشر الحالة</button></form></div>"
    return page('حالة جديدة',body)
@app.route('/channels')
def channels_page():
    body="<div style='padding:18px'><a href='/channel_new' style='display:block;background:#162B4A;color:white;text-decoration:none;padding:18px;border-radius:16px'>➕ إنشاء قناة</a><br><h3>استكشاف القنوات</h3>"
    for ch in ['أخبار السودان','رياضة السودان','تقنية','Akhbarak الرسمية']:
        body+="<div style='display:flex;gap:14px;padding:14px 0;align-items:center'><div style='width:55px;height:55px;background:#1E3A5F;border-radius:50%;text-align:center;line-height:55px;font-size:26px'>📢</div>"
        body+="<div style='flex:1'><b>"+ch+"</b><br><span style='color:#90A4AE'>10 آلاف متابع</span></div>"
        if ch in channels: body+="<a href='/channel?name="+ch+"' style='color:#2196F3;text-decoration:none'>متابَع</a>"
        else: body+="<a href='/follow?ch="+ch+"' style='background:#2196F3;color:white;text-decoration:none;padding:10px 18px;border-radius:20px'>متابعة</a>"
        body+="</div>"
    return page('استكشاف القنوات',body+"</div>")
@app.route('/follow')
def follow():
    ch=request.args.get('ch','')
    if ch and ch not in channels: channels.append(ch)
    return redirect('/channels')
@app.route('/channel_new')
def channel_new():
    body="<div style='padding:20px;text-align:center'><div style='width:90px;height:90px;background:#1E3A5F;border-radius:50%;margin:auto;line-height:90px;font-size:40px'>📢</div><br>"
    body+="<input id='c' placeholder='اسم القناة' style='width:100%;padding:16px;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    body+="<button onclick=\"var n=document.getElementById('c').value||'قناتي';window.location='/follow?ch='+encodeURIComponent(n)\" style='width:100%;background:#2196F3;color:white;padding:16px;border:none;border-radius:12px'>إنشاء القناة</button></div>"
    return page('إنشاء قناة',body)
@app.route('/channel')
def channel():
    n=request.args.get('name','قناة')
    body="<div style='text-align:center;padding:25px'><div style='width:90px;height:90px;background:#2196F3;border-radius:50%;margin:auto;line-height:90px;font-size:42px'>📢</div><h2>"+n+"</h2><p style='color:#90A4AE'>10 آلاف متابع</p></div>"
    body+="<div style='background:#4E342E;margin:14px;padding:16px;border-radius:14px'>مرحباً بكم في قناة "+n+" 🎉<br><span style='color:#BCAAA4;font-size:12px'>اليوم</span></div>"
    body+="<div style='background:#4E342E;margin:14px;padding:16px;border-radius:14px'>تابعونا لآخر التحديثات<br><span style='color:#BCAAA4;font-size:12px'>أمس</span></div>"
    return page(n,body)
@app.route('/communities')
def communities():
    body="<div style='padding:20px'><div style='text-align:center;padding:20px 0'><div style='font-size:70px'>🏘️</div><h2>ابق على تواصل مع مجتمعك</h2><p style='color:#90A4AE'>المجتمعات تجمع الأعضاء في مجموعات متعددة</p></div>"
    body+="<a href='/community_new' style='display:block;text-align:center;background:#2196F3;color:white;padding:16px;border-radius:25px;text-decoration:none'>ابدأ مجتمعك</a><br>"
    for c in state.get('communities',[]):
        body+="<a href='/chat_new?name="+c+"' style='display:flex;gap:14px;color:white;text-decoration:none;padding:14px 0'><div style='width:55px;height:55px;background:#1E3A5F;border-radius:16px;text-align:center;line-height:55px;font-size:26px'>🏘️</div><div><b>"+c+"</b><br><span style='color:#90A4AE'>مجموعة الإعلانات</span></div></a>"
    return page('المجتمعات',body+"</div>",'مجتمعات')
@app.route('/community_new')
def community_new():
    if request.args.get('name'):
        lst=state.get('communities',[]);lst.append(request.args.get('name'));state['communities']=lst;return redirect('/communities')
    body="<div style='padding:20px;text-align:center'><div style='width:90px;height:90px;background:#1E3A5F;border-radius:18px;margin:auto;line-height:90px;font-size:40px'>🏘️</div><br>"
    body+="<form><input name='name' placeholder='اسم المجتمع' style='width:100%;padding:16px;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    body+="<input placeholder='وصف المجتمع' style='width:100%;padding:16px;border-radius:12px;border:none;text-align:center;box-sizing:border-box'><br><br>"
    body+="<button style='width:100%;background:#2196F3;color:white;padding:16px;border:none;border-radius:12px'>إنشاء المجتمع</button></form></div>"
    return page('مجتمع جديد',body)
@app.route('/calls')
def calls():
    body="<div style='padding:18px'><h3>المفضلة</h3><a href='/new' style='display:flex;gap:14px;color:white;text-decoration:none;padding:10px 0'><div style='width:52px;height:52px;background:#2196F3;border-radius:50%;text-align:center;line-height:52px'>💙</div><div><b>إضافة مفضلة</b></div></a><br><h3>الأخيرة</h3>"
    for n in contacts:
        body+="<div style='display:flex;gap:14px;padding:14px 0'><div style='width:52px;height:52px;background:#1E3A5F;border-radius:50%;text-align:center;line-height:52px;font-size:24px'>👤</div>"
        body+="<div style='flex:1'><b>"+n+"</b><br><span style='color:#90A4AE'>↙ اليوم</span></div><a href='/call?name="+n+"' style='color:white;text-decoration:none;font-size:22px'>📞</a></div>"
    if not contacts: body+="<p style='color:#90A4AE;text-align:center;padding:30px'>لا توجد مكالمات حديثة</p>"
    body+="</div><a href='/new' style='position:fixed;bottom:90px;left:18px;background:#2196F3;color:white;width:58px;height:58px;border-radius:18px;text-align:center;line-height:58px;font-size:26px;text-decoration:none'>📞</a>"
    return page('المكالمات',body,'مكالمات')
@app.route('/call')
def call():
    n=request.args.get('name','')
    h="<html><head>"+S+"</head><body style='"+B+";text-align:center;padding:50px 20px'>"
    h+="<div style='width:120px;height:120px;background:#1E3A5F;border-radius:50%;margin:auto;line-height:120px;font-size:60px'>👤</div><h2>"+n+"</h2><p style='color:#90A4AE'>جارٍ الاتصال...</p><br><br>"
    h+="<div style='display:flex;justify-content:space-around;font-size:28px'><span>🔊</span><span>📹</span><span>🎤</span>"
    h+="<a href='/chats' style='background:red;color:white;width:60px;height:60px;border-radius:50%;line-height:60px;text-decoration:none'>📞</a></div></body></html>"
    return h
@app.route('/settings')
def settings():
    me=state.get('الاسم','اسمك')
    body="<div style='padding:10px 18px'><form><input placeholder='🔍 بحث في الإعدادات' style='width:100%;padding:14px;border-radius:25px;border:none;background:#162B4A;color:white;box-sizing:border-box'></form><br>"
    body+="<a href='/me' style='display:flex;gap:14px;color:white;text-decoration:none;padding:10px 0;align-items:center'>"+avatar(65)
    body+="<div style='flex:1'><b style='font-size:20px'>"+me+"</b><br><span style='color:#90A4AE'>"+(state.get('الحالة') or 'مرحباً! أنا أستخدم Akhbarak')+"</span></div><span>▦</span></a><br>"
    for ic,t,sub in [('🔑','الحساب','الإشعارات الأمنية، تغيير الرقم'),('🔒','الخصوصية','حظر جهات الاتصال، الرسائل المؤقتة'),('👤','الصورة الرمزية','إنشاء، تعديل، صورة الملف الشخصي'),('📋','القوائم','إدارة الأشخاص والمجموعات'),('💬','الدردشات','المظهر، الخلفية، سجل الدردشات'),('🔔','الإشعارات','نغمات الرسائل والمجموعات والمكالمات'),('💾','التخزين والبيانات','استخدام الشبكة، التنزيل التلقائي'),('🌐','لغة التطبيق','العربية (لغة الجهاز)'),('❓','مساعدة','مركز المساعدة، اتصل بنا، سياسة الخصوصية'),('👥','دعوة صديق',''),('🔄','تحديثات التطبيق','')]:
        body+="<a href='/set?t="+t+"' style='display:flex;gap:16px;color:white;text-decoration:none;padding:15px 0'><span style='font-size:22px'>"+ic+"</span><div><b>"+t+"</b>"
        if sub: body+="<br><span style='color:#90A4AE;font-size:13px'>"+sub+"</span>"
        body+="</div></a>"
    return page('الإعدادات',body+"</div>")
@app.route('/me',methods=['GET','POST'])
def me():
    if request.method=='POST':
        save_pic();state['الاسم']=request.form.get('myname','');state['الحالة']=request.form.get('status','');return redirect('/settings')
    body="<form method='post' enctype='multipart/form-data' style='padding:0 20px'><div style='text-align:center;padding:25px'>"
    body+="<label for='pic' style='cursor:pointer'><div id='prev'>"+avatar(140)+"</div><p style='color:#2196F3'>📷 اضغط على الصورة لاختيار صورة من صورك</p></label>"
    body+="<input id='pic' name='pic' type='file' accept='image/*' style='display:none' onchange=\"var r=new FileReader();r.onload=function(e){document.getElementById('prev').innerHTML='<img src='+e.target.result+' style=width:140px;height:140px;border-radius:50%;object-fit:cover>'};r.readAsDataURL(this.files[0])\"></div>"
    body+="<p style='color:#90A4AE'>الاسم</p><input name='myname' value='"+state.get('الاسم','')+"' placeholder='اسمك' style='width:100%;padding:16px;border-radius:12px;border:none;box-sizing:border-box'>"
    body+="<p style='color:#90A4AE'>الحالة</p><input name='status' value='"+state.get('الحالة','')+"' placeholder='مرحباً! أنا أستخدم Akhbarak' style='width:100%;padding:16px;border-radius:12px;border:none;box-sizing:border-box'>"
    body+="<p style='color:#90A4AE'>رقم الهاتف</p><div style='background:#162B4A;padding:16px;border-radius:12px'>+249 9xx xxx xxx</div><br>"
    body+="<button style='width:100%;background:#2196F3;color:white;padding:16px;border:none;border-radius:12px'>حفظ</button></form>"
    return page('الملف الشخصي',body)
SETTINGS={
'الحساب':['الإشعارات الأمنية','البريد الإلكتروني','التحقق بخطوتين','تغيير الرقم','طلب معلومات الحساب','حذف حسابي'],
'الخصوصية':['آخر ظهور ومتصل الآن','صورة الملف الشخصي','الحالة','نبذة عني','المجموعات','جهات الاتصال المحظورة','الرسائل المؤقتة','مؤقت الرسائل الافتراضي','قفل التطبيق','التشفير'],
'الصورة الرمزية':['إنشاء صورة رمزية','تعديل الصورة الرمزية','حذف الصورة الرمزية'],
'القوائم':['المفضلة','غير المقروءة','المجموعات','إنشاء قائمة جديدة'],
'الدردشات':['المظهر','خلفية الدردشة','تنزيل سجل الدردشات','النسخ الاحتياطي للدردشات','نقل الدردشات','حجم الخط','إدخال للإرسال','ظهور الوسائط في المعرض'],
'الإشعارات':['نغمة الإشعارات','الاهتزاز','إشعارات المجموعات','نغمة المكالمات','إشعارات ذات أولوية عالية'],
'التخزين والبيانات':['إدارة التخزين','استخدام الشبكة','التنزيل التلقائي للوسائط','جودة تحميل الوسائط'],
'لغة التطبيق':['العربية (لغة الجهاز)','English'],
'مساعدة':['مركز المساعدة','اتصل بنا','الشروط وسياسة الخصوصية','معلومات التطبيق'],
'دعوة صديق':['مشاركة رابط الدعوة'],
'تحديثات التطبيق':['التحقق من وجود تحديثات']}
@app.route('/set')
def set_page():
    t=request.args.get('t','الإعدادات')
    body="<div style='padding:10px 18px'>"
    for item in SETTINGS.get(t,[]):
        val=state.get('opt_'+item,'')
        body+="<a href='/opt?t="+item+"' style='display:block;color:white;text-decoration:none;padding:18px 0;border-bottom:1px solid #162B4A'>"+item
        if val: body+="<br><span style='color:#2196F3;font-size:13px'>"+val+"</span>"
        body+="</a>"
    return page(t,body+"</div>")
OPTS={
'النسخ الاحتياطي للدردشات':(['آخر نسخة احتياطية: لم يتم بعد','حساب Google: غير مرتبط','النسخ الاحتياطي عبر بيانات الهاتف','تضمين مقاطع الفيديو'],['نسخ احتياطي الآن','يومياً','أسبوعياً','شهرياً','أبداً']),
'آخر ظهور ومتصل الآن':(['من يمكنه رؤية آخر ظهور لي'],['الكل','جهات اتصالي','جهات اتصالي باستثناء...','لا أحد']),
'صورة الملف الشخصي':(['من يمكنه رؤية صورة ملفي الشخصي'],['الكل','جهات اتصالي','جهات اتصالي باستثناء...','لا أحد']),
'الحالة':(['من يمكنه رؤية تحديثات حالتي'],['جهات اتصالي','جهات اتصالي باستثناء...','المشاركة فقط مع...']),
'المظهر':(['اختر المظهر'],['فاتح','داكن','افتراضي النظام']),
'خلفية الدردشة':(['اختر الخلفية'],['افتراضية','ألوان سادة','صور من المعرض','بدون خلفية']),
'التنزيل التلقائي للوسائط':(['عند استخدام بيانات الهاتف'],['الصور فقط','الصور والصوت','كل الوسائط','لا يوجد']),
'الرسائل المؤقتة':(['اختفاء الرسائل بعد'],['24 ساعة','7 أيام','90 يوماً','إيقاف']),
'التحقق بخطوتين':(['حماية إضافية لحسابك برقم PIN'],['تفعيل','تعطيل']),
'حذف حسابي':(['سيتم حذف حسابك ورسائلك نهائياً'],['حذف حسابي'])}
@app.route('/opt')
def opt():
    t=request.args.get('t','')
    if request.args.get('v'):
        state['opt_'+t]=request.args.get('v')
        if t=='النسخ الاحتياطي للدردشات' and request.args.get('v')=='نسخ احتياطي الآن':
            state['opt_'+t]='تم النسخ الاحتياطي الآن ✅'
    info,choices=OPTS.get(t,(['إعداد '+t],['تفعيل','تعطيل']))
    body="<div style='padding:20px'>"
    for i in info: body+="<p style='color:#90A4AE'>"+i+"</p>"
    if t=='النسخ الاحتياطي للدردشات':
        body+="<div style='background:#162B4A;padding:18px;border-radius:14px;text-align:center'><div style='font-size:50px'>☁️</div><p>"+state.get('opt_'+t,'آخر نسخة احتياطية: لم يتم بعد')+"</p><p style='color:#90A4AE'>الحجم: 12 ميغابايت</p></div><br>"
    for c in choices:
        sel='✅ ' if state.get('opt_'+t)==c else '⚪ '
        body+="<a href='/opt?t="+t+"&v="+c+"' style='display:block;color:white;text-decoration:none;padding:18px 0;border-bottom:1px solid #162B4A'>"+sel+c+"</a>"
    return page(t,body+"</div>")
def devices_new():
    body="<div style='text-align:center;padding:30px 20px'><div style='font-size:70px'>💻</div><h3>استخدم Akhbarak على أجهزة أخرى</h3><p style='color:#90A4AE'>امسح رمز QR لربط جهاز</p><br>"
    body+="<div style='background:#2196F3;color:white;padding:16px;border-radius:25px'>ربط جهاز</div><p style='color:#90A4AE;margin-top:30px'>لا توجد أجهزة مرتبطة</p></div>"
    return page('الأجهزة المرتبطة',body)
@app.route('/payments')
def payments():
    return page('المدفوعات',"<div style='text-align:center;padding:40px 20px'><div style='font-size:60px'>💳</div><h3>المدفوعات</h3><p style='color:#90A4AE'>قريباً في السودان</p></div>")
def chat2():
    name=request.args.get('name','دردشة');txt=request.args.get('msg','')
    if name not in msgs: msgs[name]=[]
    if txt: msgs[name].append(txt);contacts[name]=txt
    bubbles="<div style='text-align:center'><span style='background:#162B4A;color:#FFD279;padding:8px 14px;border-radius:10px;font-size:12px'>🔒 الرسائل مشفرة من طرف إلى طرف</span></div><br><div id='msgs'>"
    for m in msgs[name]:
        mm=("<img src='"+m[4:]+"' style='max-width:220px;border-radius:10px'>" if m.startswith('IMG:') else m)
        bubbles+="<div style='background:#1565C0;color:white;padding:10px 14px;border-radius:10px 0 10px 10px;margin:6px 12px 6px auto;width:fit-content;max-width:75%'>"+mm+" <span style='font-size:11px;color:#BBDEFB'>الآن ✓✓</span></div>"
        bubbles+="<div style='background:#4E342E;color:#EFEBE9;padding:10px 14px;border-radius:0 10px 10px 10px;margin:6px auto 6px 12px;width:fit-content;max-width:75%'>تمام، وصلت 👍 <span style='font-size:11px;color:#BCAAA4'>الآن</span></div>"
    bubbles+="</div>"
    if not msgs[name]: bubbles+="<div style='text-align:center;color:#90A4AE'>ابدأ الدردشة...</div>"
    panel="<div id='attach' style='display:none;position:fixed;bottom:80px;right:12px;left:12px;background:#162B4A;border-radius:20px;padding:20px;z-index:99;box-shadow:0 4px 20px black'>"
    panel+="<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:18px;text-align:center;font-size:13px'>"
    items=[('🖼️','المعرض','#7B1FA2',"document.getElementById('f_gal').click()"),('📷','الكاميرا','#C2185B',"document.getElementById('f_cam').click()"),('📍','الموقع','#2E7D32','sendLoc()'),('👤','جهة اتصال','#1565C0','sendContact()'),('📊','استطلاع رأي','#00838F','sendPoll()'),('📄','مستند','#4527A0',"document.getElementById('f_doc').click()"),('📊','مناسبة','#C2185B','sendPoll()'),('🖼️','صور AI','#1565C0',"document.getElementById('f_gal').click()")]
    for ic,lb,cl,fn in items:
        panel+="<div onclick=\""+fn+"\" style='cursor:pointer'><div style='width:58px;height:58px;background:"+cl+";border-radius:50%;margin:auto;line-height:58px;font-size:26px'>"+ic+"</div>"+lb+"</div>"
    panel+="</div></div>"
    panel+="<input id='f_gal' type='file' accept='image/*,video/*' style='display:none' onchange='sendFile(this)'>"
    panel+="<input id='f_cam' type='file' accept='image/*' capture='environment' style='display:none' onchange='sendFile(this)'>"
    panel+="<input id='f_doc' type='file' style='display:none' onchange='sendFile(this)'>"
    js="<script>"
    js+="function toggleAttach(){var a=document.getElementById('attach');a.style.display=a.style.display=='block'?'none':'block'}"
    js+="function addMsg(html){var d=document.createElement('div');d.style.cssText='background:#1565C0;color:white;padding:10px 14px;border-radius:10px 0 10px 10px;margin:6px 12px 6px auto;width:fit-content;max-width:75%';d.innerHTML=html;document.getElementById('msgs').appendChild(d);window.scrollTo(0,document.body.scrollHeight)}"
    js+="function sendFile(inp){if(!inp.files[0])return;var fd=new FormData();fd.append('file',inp.files[0]);fetch('/sendfile?name='+encodeURIComponent('"+name+"'),{method:'POST',body:fd}).then(function(){location.reload()})}function sendLoc(){toggleAttach();navigator.geolocation.getCurrentPosition(function(p){addMsg('📍 موقعي: '+p.coords.latitude.toFixed(5)+', '+p.coords.longitude.toFixed(5))},function(){addMsg('📍 ما قدرت أجيب الموقع')})}"
    js+="function sendContact(){toggleAttach();var n=prompt('اسم جهة الاتصال');if(n)addMsg('👤 '+n)}"
    js+="function sendPoll(){toggleAttach();var q=prompt('سؤال الاستطلاع');if(q)addMsg('📊 '+q+'<br>⚪ نعم<br>⚪ لا')}"
    js+="var rec,chunks=[],recording=false;"
    js+="function micClick(){var inp=document.getElementById('msg');if(inp.value.trim()){document.getElementById('sendform').submit();return}"
    js+="if(recording){rec.stop();recording=false;document.getElementById('micbtn').textContent='🎤';return}"
    js+="navigator.mediaDevices.getUserMedia({audio:true}).then(function(s){rec=new MediaRecorder(s);chunks=[];rec.ondataavailable=function(e){chunks.push(e.data)};"
    js+="rec.onstop=function(){var url=URL.createObjectURL(new Blob(chunks,{type:'audio/webm'}));addMsg('🎤 <audio controls src='+url+' style=height:35px></audio>');s.getTracks().forEach(function(t){t.stop()})};"
    js+="rec.start();recording=true;document.getElementById('micbtn').textContent='⏹️'}).catch(function(){alert('اسمح باستخدام المايك')})}"
    js+="function typing(){var v=document.getElementById('msg').value.trim();document.getElementById('micbtn').textContent=v?'➤':'🎤'}"
    js+="</script>"
    mn="<span style='position:relative'><a href='/call?name="+name+"&type=video' style='color:white;text-decoration:none'>📹</a> &nbsp;<a href='/call?name="+name+"&type=voice' style='color:white;text-decoration:none'>📞</a> &nbsp;"
    mn+="<span onclick=\"var m=document.getElementById('menu');m.style.display=m.style.display=='block'?'none':'block'\" style='cursor:pointer;font-size:24px'>⋮</span>"
    mn+="<div id='menu' style='display:none;position:absolute;left:0;top:38px;background:#162B4A;border-radius:14px;width:230px;box-shadow:0 4px 20px black;padding:8px 0;font-size:16px;font-weight:normal;z-index:99'>"
    for u,t,c in [('/contact?name='+name,'عرض جهة الاتصال','white'),('/mute?name='+name,'كتم الإشعارات','white'),('/opt?t=خلفية الدردشة','خلفية الدردشة','white'),('/starred','الرسائل المميزة بنجمة','white'),('/clear?name='+name,'مسح الدردشة','white'),('/block?name='+name,'حظر','red')]:
        mn+="<a href='"+u+"' style='display:block;color:"+c+";text-decoration:none;padding:14px 18px'>"+t+"</a>"
    mn+="</div></span>"
    h="<html><head>"+S+"</head><body style='"+B+";direction:rtl'>"
    h+="<div style='"+TOP+"'><span><span onclick='history.back()' style='cursor:pointer'>→</span> 👤 <a href='/contact?name="+name+"' style='color:white;text-decoration:none'>"+name+"</a><br><small style='font-size:12px;font-weight:normal;color:#90A4AE'>&nbsp;&nbsp;&nbsp;متصل الآن</small></span>"+mn+"</div>"
    h+="<div style='padding:95px 5px 90px'>"+bubbles+"</div>"+panel+js
    h+="<form id='sendform' style='position:fixed;bottom:0;left:0;right:0;padding:10px;display:flex;gap:8px'><input type='hidden' name='name' value='"+name+"'>"
    h+="<div style='flex:1;background:#162B4A;border-radius:25px;display:flex;align-items:center;padding:0 12px'><span>😊</span><input id='msg' name='msg' oninput='typing()' placeholder='الرسالة' style='flex:1;padding:14px;border:none;background:transparent;color:white;outline:none'>"
    h+="<span onclick='toggleAttach()' style='cursor:pointer;font-size:20px'>📎</span>&nbsp;<span onclick=\"document.getElementById('f_cam').click()\" style='cursor:pointer;font-size:20px'>📷</span></div>"
    h+="<button type='button' id='micbtn' onclick='micClick()' style='background:#2196F3;color:white;border:none;width:50px;height:50px;border-radius:50%;font-size:20px'>🎤</button></form></body></html>"
    return h
app.view_functions['chat_new']=chat2
@app.route('/sendfile',methods=['POST'])
def sendfile():
    name=request.args.get('name','دردشة')
    f=request.files.get('file')
    if name not in msgs: msgs[name]=[]
    if f and f.filename:
        if f.mimetype.startswith('image/'):
            msgs[name].append('IMG:data:'+f.mimetype+';base64,'+base64.b64encode(f.read()).decode())
        else:
            msgs[name].append('📄 '+f.filename)
import datetime
@app.route('/delmsg')
def delmsg():
    n=request.args.get('name','');i=int(request.args.get('i',0))
    if n in msgs and 0<=i<len(msgs[n]): msgs[n].pop(i)
    return redirect('/chat_new?name='+n)
@app.route('/react')
def react():
    n=request.args.get('name','');i=int(request.args.get('i',0))
    if n in msgs and 0<=i<len(msgs[n]): msgs[n][i]+=' ❤️'
    return redirect('/chat_new?name='+n)
@app.route('/unarchive')
def unarchive():
    n=request.args.get('name','');state['arch_'+n]=False;return redirect('/archived')
def archived2():
    body=''
    for n in contacts:
        if state.get('arch_'+n):
            body+="<div style='display:flex;justify-content:space-between;padding:16px 18px'><a href='/chat_new?name="+n+"' style='color:white;text-decoration:none'>👤 "+n+"</a><a href='/unarchive?name="+n+"' style='color:#2196F3;text-decoration:none'>إلغاء الأرشفة</a></div>"
    return page('مؤرشفة',body or "<p style='text-align:center;color:#90A4AE;padding:40px'>لا توجد دردشات مؤرشفة</p>")
app.view_functions['archived']=archived2
def status2():
    body="<div style='text-align:center;padding:30px 20px'>"
    if state.get('status_pic'):
        body+="<img src='"+state['status_pic']+"' style='max-width:100%;border-radius:18px'><br><br>"
    body+="<div style='background:#1565C0;border-radius:18px;height:300px;display:flex;align-items:center;justify-content:center'>"
    body+="<form action='/updates' style='width:85%'><input name='status' placeholder='اكتب حالتك...' style='width:100%;background:transparent;border:none;color:white;font-size:26px;text-align:center;outline:none;box-sizing:border-box'></div><br>"
    body+="<button style='background:#2196F3;color:white;border:none;padding:16px 40px;border-radius:30px'>➤ نشر الحالة</button></form><br>"
    body+="<form method='post' action='/status_pic' enctype='multipart/form-data'><label style='background:#162B4A;padding:16px 30px;border-radius:30px;cursor:pointer'>🖼️ حالة صورة / فيديو<input name='pic' type='file' accept='image/*,video/*' style='display:none' onchange='this.form.submit()'></label></form></div>"
    return page('حالة جديدة',body)
app.view_functions['status_new']=status2
@app.route('/status_pic',methods=['POST'])
def status_pic():
    f=request.files.get('pic')
    if f and f.filename:
        state['status_pic']="data:"+f.mimetype+";base64,"+base64.b64encode(f.read()).decode()
        state['الحالة']='📷 حالة صورة'
    return redirect('/updates')
def group2():
    body="<div style='padding:20px'><div style='text-align:center'><div style='width:90px;height:90px;background:#1E3A5F;border-radius:50%;margin:auto;line-height:90px;font-size:40px'>👥</div><br>"
    body+="<input id='g' placeholder='اسم المجموعة...' style='width:100%;padding:16px;border-radius:12px;border:none;text-align:center;box-sizing:border-box'></div><br><p style='color:#90A4AE'>إضافة أعضاء</p>"
    for n in contacts:
        body+="<label style='display:flex;gap:14px;padding:14px 0'><input type='checkbox' class='mem' value='"+n+"'><span>👤 "+n+"</span></label>"
    if not contacts: body+="<p style='color:#90A4AE'>لا توجد جهات اتصال بعد، أضف دردشة أولاً</p>"
    body+="<br><button onclick=\"var n=document.getElementById('g').value||'مجموعة جديدة';var m=[...document.querySelectorAll('.mem:checked')].map(x=>x.value).join('، ');window.location='/chat_new?name='+encodeURIComponent(n)+'&msg='+encodeURIComponent('👥 الأعضاء: '+m)\" style='width:100%;background:#2196F3;color:white;padding:16px;border:none;border-radius:12px'>إنشاء المجموعة</button></div>"
    return page('مجموعة جديدة',body)
app.view_functions['new_group']=group2
def chat3():
    name=request.args.get('name','دردشة');txt=request.args.get('msg','')
    if name not in msgs: msgs[name]=[]
    now=datetime.datetime.now().strftime('%I:%M %p')
    if txt: msgs[name].append(txt+'\t'+now);contacts[name]=txt
    bubbles="<div style='text-align:center'><span style='background:#162B4A;color:#FFD279;padding:8px 14px;border-radius:10px;font-size:12px'>🔒 الرسائل مشفرة من طرف إلى طرف</span></div><br><div id='msgs'>"
    for i,m0 in enumerate(msgs[name]):
        m,t=(m0.rsplit('\t',1)+[''])[:2] if '\t' in m0 else (m0,'الآن')
        if m.startswith('IMG:'): mm="<img src='"+m[4:]+"' style='max-width:220px;border-radius:10px'>"
        elif m.startswith('AUD:'): mm="🎤 <audio controls src='"+m[4:]+"' style='height:35px'></audio>"
        else: mm=m
        bubbles+="<div ontouchstart=\"lpmsg("+str(i)+",'"+m.replace("'","")+"')\" ontouchend='lpc()' oncontextmenu=\"lpmsg("+str(i)+",'"+m.replace("'","")+"');return false\" style='background:#1565C0;color:white;padding:10px 14px;border-radius:10px 0 10px 10px;margin:6px 12px 6px auto;width:fit-content;max-width:75%;user-select:none'>"+mm+" <span style='font-size:11px;color:#BBDEFB'>"+t+" ✓✓</span></div>"
        bubbles+="<div style='background:#4E342E;color:#EFEBE9;padding:10px 14px;border-radius:0 10px 10px 10px;margin:6px auto 6px 12px;width:fit-content;max-width:75%'>تمام، وصلت 👍 <span style='font-size:11px;color:#BCAAA4'>"+t+"</span></div>"
    bubbles+="</div>"
    bar="<div id='msgbar' style='display:none;position:fixed;top:0;left:0;right:0;background:#12233F;padding:16px 18px;z-index:99;justify-content:space-between;font-size:22px'>"
    bar+="<span onclick=\"document.getElementById('msgbar').style.display='none'\" style='cursor:pointer'>→</span>"
    bar+="<span style='display:flex;gap:20px'><a id='m_react' href='#' style='text-decoration:none'>❤️</a><span onclick='copyMsg()' style='cursor:pointer'>📋</span><a href='/starred' style='text-decoration:none'>⭐</a><span onclick='replyMsg()' style='cursor:pointer'>↩️</span><a id='m_del' href='#' style='text-decoration:none'>🗑️</a></span></div>"
    panel="<div id='attach' style='display:none;position:fixed;bottom:80px;right:12px;left:12px;background:#162B4A;border-radius:20px;padding:20px;z-index:99;box-shadow:0 4px 20px black'>"
    panel+="<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:18px;text-align:center;font-size:13px'>"
    items=[('🖼️','المعرض','#7B1FA2',"document.getElementById('f_gal').click()"),('📷','الكاميرا','#C2185B',"document.getElementById('f_cam').click()"),('📍','الموقع','#2E7D32','sendLoc()'),('👤','جهة اتصال','#1565C0','sendContact()'),('📊','استطلاع رأي','#00838F','sendPoll()'),('📄','مستند','#4527A0',"document.getElementById('f_doc').click()"),('📅','مناسبة','#C2185B','sendPoll()'),('🖼️','صور AI','#1565C0',"document.getElementById('f_gal').click()")]
    for ic,lb,cl,fn in items:
        panel+="<div onclick=\""+fn+"\" style='cursor:pointer'><div style='width:58px;height:58px;background:"+cl+";border-radius:50%;margin:auto;line-height:58px;font-size:26px'>"+ic+"</div>"+lb+"</div>"
    panel+="</div></div>"
    panel+="<div id='emojis' style='display:none;position:fixed;bottom:80px;right:12px;left:12px;background:#162B4A;border-radius:20px;padding:18px;z-index:99;font-size:30px;line-height:1.8'>"
    for e in '😀😂🤣😊😍😘😎🤔😴😢😭😡👍👎👏🙏🔥❤️💙🎉🇸🇩☕⚽':
        panel+="<span onclick=\"addEmoji('"+e+"')\" style='cursor:pointer'>"+e+"</span> "
    panel+="</div>"
    panel+="<input id='f_gal' type='file' accept='image/*,video/*' style='display:none' onchange='sendFile(this)'>"
    panel+="<input id='f_cam' type='file' accept='image/*' capture='environment' style='display:none' onchange='sendFile(this)'>"
    panel+="<input id='f_doc' type='file' style='display:none' onchange='sendFile(this)'>"
    js="<script>var curMsg='';"
    js+="function lpmsg(i,m){curMsg=m;timer=setTimeout(function(){var e=encodeURIComponent('"+name+"');document.getElementById('m_del').href='/delmsg?name='+e+'&i='+i;document.getElementById('m_react').href='/react?name='+e+'&i='+i;document.getElementById('msgbar').style.display='flex'},500)}"
    js+="var timer;function lpc(){clearTimeout(timer)}"
    js+="function copyMsg(){navigator.clipboard.writeText(curMsg);alert('اتنسخت')}"
    js+="function replyMsg(){document.getElementById('msg').value='↩️ '+curMsg+' : ';document.getElementById('msgbar').style.display='none';typing()}"
    js+="function toggleAttach(){var a=document.getElementById('attach');a.style.display=a.style.display=='block'?'none':'block';document.getElementById('emojis').style.display='none'}"
    js+="function toggleEmoji(){var a=document.getElementById('emojis');a.style.display=a.style.display=='block'?'none':'block';document.getElementById('attach').style.display='none'}"
    js+="function addEmoji(e){document.getElementById('msg').value+=e;typing()}"
    js+="function goMsg(t){location.href='/chat_new?name='+encodeURIComponent('"+name+"')+'&msg='+encodeURIComponent(t)}"
    js+="function sendFile(inp){if(!inp.files[0])return;var fd=new FormData();fd.append('file',inp.files[0]);fetch('/sendfile?name='+encodeURIComponent('"+name+"'),{method:'POST',body:fd}).then(function(){location.reload()})}"
    js+="function sendLoc(){navigator.geolocation.getCurrentPosition(function(p){goMsg('📍 موقعي: '+p.coords.latitude.toFixed(5)+', '+p.coords.longitude.toFixed(5))},function(){alert('ما قدرت أجيب الموقع')})}"
    js+="function sendContact(){var n=prompt('اسم جهة الاتصال');if(n)goMsg('👤 '+n)}"
    js+="function sendPoll(){var q=prompt('سؤال الاستطلاع');if(q)goMsg('📊 '+q+' | ⚪ نعم ⚪ لا')}"
    js+="var rec,chunks=[],recording=false;"
    js+="function micClick(){var inp=document.getElementById('msg');if(inp.value.trim()){document.getElementById('sendform').submit();return}"
    js+="if(recording){rec.stop();recording=false;document.getElementById('micbtn').textContent='🎤';return}"
    js+="navigator.mediaDevices.getUserMedia({audio:true}).then(function(s){rec=new MediaRecorder(s);chunks=[];rec.ondataavailable=function(e){chunks.push(e.data)};"
    js+="rec.onstop=function(){var fd=new FormData();fd.append('file',new Blob(chunks,{type:'audio/webm'}),'voice.webm');fetch('/sendfile?name='+encodeURIComponent('"+name+"'),{method:'POST',body:fd}).then(function(){location.reload()});s.getTracks().forEach(function(t){t.stop()})};"
    js+="rec.start();recording=true;document.getElementById('micbtn').textContent='⏹️'}).catch(function(){alert('اسمح باستخدام المايك')})}"
    js+="function typing(){document.getElementById('micbtn').textContent=document.getElementById('msg').value.trim()?'➤':'🎤'}"
    js+="</script>"
    mn="<span style='position:relative'><a href='/call?name="+name+"&type=video' style='color:white;text-decoration:none'>📹</a> &nbsp;<a href='/call?name="+name+"&type=voice' style='color:white;text-decoration:none'>📞</a> &nbsp;"
    mn+="<span onclick=\"var m=document.getElementById('menu');m.style.display=m.style.display=='block'?'none':'block'\" style='cursor:pointer;font-size:24px'>⋮</span>"
    mn+="<div id='menu' style='display:none;position:absolute;left:0;top:38px;background:#162B4A;border-radius:14px;width:230px;box-shadow:0 4px 20px black;padding:8px 0;font-size:16px;font-weight:normal;z-index:99'>"
    for u,t,c in [('/contact?name='+name,'عرض جهة الاتصال','white'),('/mute?name='+name,'كتم الإشعارات','white'),('/opt?t=خلفية الدردشة','خلفية الدردشة','white'),('/starred','الرسائل المميزة بنجمة','white'),('/clear?name='+name,'مسح الدردشة','white'),('/block?name='+name,'حظر','red')]:
        mn+="<a href='"+u+"' style='display:block;color:"+c+";text-decoration:none;padding:14px 18px'>"+t+"</a>"
    mn+="</div></span>"
    h="<html><head>"+S+"</head><body style='"+B+";direction:rtl'>"
    h+="<div style='"+TOP+"'><span><span onclick='history.back()' style='cursor:pointer'>→</span> 👤 <a href='/contact?name="+name+"' style='color:white;text-decoration:none'>"+name+"</a><br><small style='font-size:12px;font-weight:normal;color:#90A4AE'>&nbsp;&nbsp;&nbsp;متصل الآن</small></span>"+mn+"</div>"
    h+="<div style='padding:95px 5px 90px'>"+bubbles+"</div>"+bar+panel+js
    h+="<form id='sendform' style='position:fixed;bottom:0;left:0;right:0;padding:10px;display:flex;gap:8px'><input type='hidden' name='name' value='"+name+"'>"
    h+="<div style='flex:1;background:#162B4A;border-radius:25px;display:flex;align-items:center;padding:0 12px'><span onclick='toggleEmoji()' style='cursor:pointer;font-size:20px'>😊</span><input id='msg' name='msg' oninput='typing()' placeholder='الرسالة' style='flex:1;padding:14px;border:none;background:transparent;color:white;outline:none'>"
    h+="<span onclick='toggleAttach()' style='cursor:pointer;font-size:20px'>📎</span>&nbsp;<span onclick=\"document.getElementById('f_cam').click()\" style='cursor:pointer;font-size:20px'>📷</span></div>"
    h+="<button type='button' id='micbtn' onclick='micClick()' style='background:#2196F3;color:white;border:none;width:50px;height:50px;border-radius:50%;font-size:20px'>🎤</button></form></body></html>"
    return h
app.view_functions['chat_new']=chat3
# حفظ الصوتية
old_sendfile=app.view_functions['sendfile']
def sendfile2():
    name=request.args.get('name','دردشة');f=request.files.get('file')
    if name not in msgs: msgs[name]=[]
    if f and f.filename:
        now=datetime.datetime.now().strftime('%I:%M %p')
        if f.mimetype.startswith('image/'):
            msgs[name].append('IMG:data:'+f.mimetype+';base64,'+base64.b64encode(f.read()).decode()+'\t'+now);contacts[name]='📷 صورة'
        elif f.mimetype.startswith('audio/') or f.filename.endswith('.webm'):
            msgs[name].append('AUD:data:audio/webm;base64,'+base64.b64encode(f.read()).decode()+'\t'+now);contacts[name]='🎤 صوتية'
        else:
            msgs[name].append('📄 '+f.filename+'\t'+now);contacts[name]='📄 مستند'
    return redirect('/chat_new?name='+name)
app.view_functions['sendfile']=sendfile2
@app.route('/endcall')
def endcall():
    import datetime
    n=request.args.get('name','');t=request.args.get('type','voice');d=request.args.get('dur','0:00')
    if n not in msgs: msgs[n]=[]
    label='📹 مكالمة فيديو' if t=='video' else '📞 مكالمة صوتية'
    now=datetime.datetime.now().strftime('%I:%M %p')
    msgs[n].append(label+' • '+d+'\t'+now);contacts[n]=label
    return redirect('/chat_new?name='+n)
def call2():
    n=request.args.get('name','');t=request.args.get('type','voice')
    js="<script>var sec=0;setInterval(function(){sec++;var m=Math.floor(sec/60),s=sec%60;document.getElementById('timer').textContent=m+':'+(s<10?'0':'')+s},1000);"
    js+="function endCall(){var d=document.getElementById('timer').textContent;location.href='/endcall?name='+encodeURIComponent('"+n+"')+'&type="+t+"&dur='+d}"
    js+="function tog(el,on,off){el.textContent=el.textContent==on?off:on;el.style.background=el.textContent==off?'white':'#263238';el.style.color=el.textContent==off?'black':'white'}"
    if t=='video':
        js+="navigator.mediaDevices.getUserMedia({video:{facingMode:'user'},audio:true}).then(function(s){document.getElementById('cam').srcObject=s}).catch(function(){alert('اسمح باستخدام الكاميرا')});"
        js+="function flip(){navigator.mediaDevices.getUserMedia({video:{facingMode:'environment'}}).then(function(s){document.getElementById('cam').srcObject=s})}"
    js+="</script>"
    if t=='video':
        h="<html><head>"+S+"</head><body style='margin:0;background:black;color:white;font-family:sans-serif;direction:rtl;overflow:hidden'>"
        h+="<video id='cam' autoplay playsinline muted style='position:fixed;inset:0;width:100%;height:100%;object-fit:cover'></video>"
        h+="<div style='position:fixed;top:35px;left:0;right:0;text-align:center;text-shadow:0 1px 5px black'><b style='font-size:20px'>"+n+"</b><br><span id='timer'>يرن...</span></div>"
        h+="<div style='position:fixed;top:35px;right:16px;display:flex;flex-direction:column;gap:16px'>"
        for ic,fn in [('👤➕',''),('🔄','flip()'),('🔦','')]:
            h+="<div onclick=\""+fn+"\" style='width:56px;height:56px;background:rgba(0,0,0,.65);border-radius:50%;text-align:center;line-height:56px;font-size:22px;cursor:pointer'>"+ic+"</div>"
        h+="</div>"
        h+="<div style='position:fixed;bottom:28px;right:14px;left:14px;background:rgba(20,30,45,.92);border-radius:35px;padding:14px;display:flex;justify-content:space-around;align-items:center'>"
        h+="<div onclick='endCall()' style='width:58px;height:58px;background:red;border-radius:50%;text-align:center;line-height:58px;font-size:26px;cursor:pointer'>📞</div>"
        h+="<div onclick=\"tog(this,'🎤','🔇')\" style='width:52px;height:52px;background:#263238;border-radius:50%;text-align:center;line-height:52px;font-size:22px;cursor:pointer'>🎤</div>"
        h+="<div onclick=\"tog(this,'📹','🚫')\" style='width:52px;height:52px;background:#263238;border-radius:50%;text-align:center;line-height:52px;font-size:22px;cursor:pointer'>📹</div>"
        h+="<div onclick=\"tog(this,'🔊','🔈')\" style='width:52px;height:52px;background:white;color:black;border-radius:50%;text-align:center;line-height:52px;font-size:22px;cursor:pointer'>🔊</div>"
        h+="<div style='width:52px;height:52px;background:#263238;border-radius:50%;text-align:center;line-height:52px;font-size:22px'>•••</div></div>"+js+"</body></html>"
        return h
    h="<html><head>"+S+"</head><body style='"+B+";text-align:center;direction:rtl;padding:35px 18px'>"
    h+="<div style='display:flex;justify-content:space-between'><div style='width:52px;height:52px;background:#162B4A;border-radius:50%;line-height:52px'>👤➕</div>"
    h+="<div><b style='font-size:20px'>"+n+"</b><br><span style='color:#90A4AE;font-size:13px'>🔒 مشفرة تماماً بين الطرفين</span><br><span id='timer' style='color:#90A4AE'>يرن...</span></div>"
    h+="<div style='width:52px;height:52px;background:#162B4A;border-radius:50%;line-height:52px'>⤢</div></div>"
    h+="<div style='width:210px;height:210px;background:#1E3A5F;border-radius:50%;margin:70px auto;line-height:210px;font-size:100px'>👤</div>"
    h+="<div style='background:#12233F;border-radius:28px;padding:26px 10px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px 0'>"
    btns=[('🔇','كتم',"tog(this,'🔇','🎤')",'#263238'),('📹','فيديو',"location.href='/call?name="+n+"&type=video'",'#263238'),('🔊','السماعة',"tog(this,'🔊','🔈')",'#263238'),('📞','إنهاء المكالمة','endCall()','red'),('⬆️','المشاركة','', '#263238'),('•••','المزيد','', '#263238')]
    for ic,lb,fn,cl in btns:
        h+="<div><div onclick=\""+fn+"\" style='width:68px;height:68px;background:"+cl+";border-radius:50%;margin:auto;line-height:68px;font-size:28px;cursor:pointer'>"+ic+"</div><p style='margin:8px 0 0'>"+lb+"</p></div>"
    h+="</div>"+js+"</body></html>"
    return h
app.view_functions['call']=call2
import re,datetime
@app.route('/starmsg')
def starmsg():
    n=request.args.get('name','');i=int(request.args.get('i',0))
    if n in msgs and 0<=i<len(msgs[n]):
        state.setdefault('starred_list',[]).append((n,msgs[n][i].split('\t')[0]))
    return redirect('/chat_new?name='+n)
def starred2():
    body=''
    for n,m in state.get('starred_list',[]):
        body+="<div style='padding:16px 18px;border-bottom:1px solid #162B4A'><b>"+n+"</b><br><span style='color:#CFD8DC'>"+m+"</span></div>"
    return page('الرسائل المميزة بنجمة',body or "<p style='text-align:center;color:#90A4AE;padding:40px'>لا توجد رسائل مميزة</p>")
app.view_functions['starred']=starred2
_old_chat=app.view_functions['chat_new']
def chat_fixed():
    name=request.args.get('name','دردشة');txt=request.args.get('msg','')
    if txt:
        if state.get('block_'+name):
            return page(name,"<div style='text-align:center;padding:60px 25px'><p style='font-size:50px'>🚫</p><p>لقد حظرت "+name+"، لا يمكنك إرسال رسائل</p><br><a href='/block?name="+name+"' style='background:#2196F3;color:white;padding:14px 30px;border-radius:25px;text-decoration:none'>إلغاء الحظر</a></div>")
        if name not in msgs: msgs[name]=[]
        msgs[name].append(txt+'\t'+datetime.datetime.now().strftime('%I:%M %p'));contacts[name]=txt
        return redirect('/chat_new?name='+name)
    h=_old_chat()
    # شيل الرد التلقائي
    h=re.sub(r"<div style='background:#4E342E.*?</div>",'',h)
    # إصلاح الأسماء والرسائل الفيها علامات
    h=re.sub(r"ontouchstart=\"lpmsg\((\d+),'.*?'\)\" ontouchend='lpc\(\)' oncontextmenu=\"lpmsg\(\d+,'.*?'\)",
             r"data-i='\1' ontouchstart='lpmsg2(this)' ontouchend='lpc()' oncontextmenu='lpmsg2(this);return false'",h)
    h=h.replace("<a href='/starred' style='text-decoration:none'>⭐</a>",
                "<a id='m_star' href='#' style='text-decoration:none'>⭐</a>",1)
    h=h.replace('</body>',"""<script>
function lpmsg2(el){curMsg=el.textContent.trim();var i=el.getAttribute('data-i');
timer=setTimeout(function(){var e=encodeURIComponent('"""+name+"""');
document.getElementById('m_del').href='/delmsg?name='+e+'&i='+i;
document.getElementById('m_react').href='/react?name='+e+'&i='+i;
document.getElementById('m_star').href='/starmsg?name='+e+'&i='+i;
document.getElementById('msgbar').style.display='flex'},500)}
</script></body>""")
    return h
app.view_functions['chat_new']=chat_fixed
# التحقق من رقم التلفون والكود
for fname,js in [
 ('login',"<script>document.querySelector('form').onsubmit=function(){var v=document.querySelector('input').value.replace(/\\D/g,'');if(v.length<9){alert('أدخل رقم تلفون صحيح، 9 أرقام على الأقل');return false}}</script>"),
 ('verify',"<script>document.querySelector('form').onsubmit=function(){var v=document.querySelector('input').value.trim();if(v!='1234'){alert('الكود غير صحيح، كود التجربة هو 1234');return false}}</script>")]:
    if fname in app.view_functions:
        old=app.view_functions[fname]
        def wrap(old=old,js=js):
            h=old()
            return h.replace('</body>',js+'</body>') if isinstance(h,str) else h
        app.view_functions[fname]=wrap
import re
# شيل المدفوعات من الإعدادات
if 'settings' in app.view_functions:
    _old_set=app.view_functions['settings']
    def settings2():
        h=_old_set()
        if isinstance(h,str):
            h=re.sub(r"<a[^>]*>[^<]*مدفوعات[^<]*</a>",'',h)
            h=re.sub(r"<div[^>]*>(?:(?!</div>).)*مدفوعات(?:(?!</div>).)*</div>",'',h,flags=re.S)
        return h
    app.view_functions['settings']=settings2
# علامات الصح
_old_chat2=app.view_functions['chat_new']
def chat_ticks():
    h=_old_chat2()
    if not isinstance(h,str): return h
    name=request.args.get('name','دردشة')
    h=h.replace(' ✓✓</span>'," <span class='tick' style='color:black;font-weight:bold'>✓</span></span>")
    h=h.replace('</body>',"""<script>
var ticks=document.querySelectorAll('.tick');
ticks.forEach(function(t,i){
  var key='tick_"""+name+"""_'+i+'_'+t.parentNode.textContent.length;
  var first=localStorage.getItem(key);
  if(!first){first=Date.now();localStorage.setItem(key,first)}
  function upd(){
    var age=(Date.now()-first)/1000;
    if(age<3){t.textContent='✓';t.style.color='black'}
    else if(age<7){t.textContent='✓✓';t.style.color='black'}
    else{t.textContent='✓✓';t.style.color='#00E676'}
  }
  upd();setInterval(upd,1000);
});
</script></body>""")
    return h
app.view_functions['chat_new']=chat_ticks
import json,os,re
# 1) الحفظ الدائم
if os.path.exists('data.json'):
    try:
        d=json.load(open('data.json'))
        msgs.update(d.get('msgs',{}));contacts.update(d.get('contacts',{}))
        state.update({k:v for k,v in d.get('state',{}).items() if k!='starred_list'})
        state['starred_list']=[tuple(x) for x in d.get('state',{}).get('starred_list',[])]
    except: pass
@app.after_request
def save_all(r):
    try: json.dump({'msgs':msgs,'contacts':contacts,'state':state},open('data.json','w'))
    except: pass
    return r
# 2) المظهر والخلفية وحجم الخط
THEME="""<script>
var th=localStorage.getItem('theme'),fs=localStorage.getItem('fontsize'),wp=localStorage.getItem('wallpaper');
if(th=='light'){document.body.style.background='#ECEFF1';document.body.style.color='#102A43'}
if(fs)document.body.style.fontSize=fs+'px';
if(wp&&location.pathname=='/chat_new')document.body.style.background=wp;
</script>"""
for fname in list(app.view_functions):
    if fname=='static': continue
    old=app.view_functions[fname]
    def wrap(old=old):
        h=old()
        return h.replace('</body>',THEME+'</body>') if isinstance(h,str) and '</body>' in h else h
    app.view_functions[fname]=wrap
def opt2():
    t=request.args.get('t','')
    choices={
     'المظهر':[('فاتح',"localStorage.setItem('theme','light')"),('داكن',"localStorage.setItem('theme','dark')")],
     'خلفية الدردشة':[('أزرق غامق',"localStorage.setItem('wallpaper','#0B1F3A')"),('أخضر غامق',"localStorage.setItem('wallpaper','#0B2E1F')"),('أسود',"localStorage.setItem('wallpaper','#000000')"),('بنفسجي',"localStorage.setItem('wallpaper','#2A0B3A')")],
     'حجم الخط':[('صغير',"localStorage.setItem('fontsize','14')"),('متوسط',"localStorage.setItem('fontsize','17')"),('كبير',"localStorage.setItem('fontsize','20')")],
     'اللغة':[('العربية',""),('English',"alert('English coming in the app version')")],
    }
    if t in choices:
        body=''
        for lb,js in choices[t]:
            body+="<div onclick=\""+js+";location.reload()\" style='padding:18px;border-bottom:1px solid #162B4A;cursor:pointer'>"+lb+"</div>"
        return page(t,body)
    if t=='حذف الحساب':
        return page(t,"<div style='text-align:center;padding:50px 25px'><p style='font-size:50px'>⚠️</p><p>حذف الحساب حيمسح كل رسايلك وبياناتك نهائياً</p><br><a href='/delete_account' style='background:red;color:white;padding:14px 35px;border-radius:25px;text-decoration:none'>حذف حسابي</a></div>")
    return page(t,"<div style='padding:20px'><label style='display:flex;justify-content:space-between;padding:16px 0'>تفعيل<input type='checkbox' checked onchange=\"fetch('/toggle?k="+t+"&v='+(this.checked?1:0))\"></label></div>")
app.view_functions['opt']=opt2
@app.route('/toggle')
def toggle():
    state[request.args.get('k','')]=request.args.get('v')=='1';return 'ok'
@app.route('/delete_account')
def delete_account():
    msgs.clear();contacts.clear();state.clear()
    if os.path.exists('data.json'): os.remove('data.json')
    return redirect('/')
# 3) القناة والمجتمع والحالة
@app.route('/channel_post')
def channel_post():
    txt=request.args.get('txt','')
    if txt: state.setdefault('channel_posts',[]).append(txt)
    return redirect('/channel')
@app.route('/community_add')
def community_add():
    txt=request.args.get('txt','')
    if txt: state.setdefault('community_groups',[]).append(txt)
    return redirect('/community')
for fname,extra in [
 ('channel',lambda:"<div style='padding:18px'><form action='/channel_post' style='display:flex;gap:8px'><input name='txt' placeholder='انشر في القناة...' style='flex:1;padding:14px;border-radius:25px;border:none'><button style='background:#2196F3;color:white;border:none;width:48px;border-radius:50%'>➤</button></form>"+
   ''.join("<div style='background:#162B4A;padding:16px;border-radius:14px;margin-top:14px'>📢 "+p+"</div>" for p in state.get('channel_posts',[]))+"</div>"),
 ('community',lambda:"<div style='padding:18px'><form action='/community_add' style='display:flex;gap:8px'><input name='txt' placeholder='اسم مجموعة جديدة...' style='flex:1;padding:14px;border-radius:25px;border:none'><button style='background:#2196F3;color:white;border:none;padding:0 20px;border-radius:25px'>إضافة</button></form>"+
   ''.join("<a href='/chat_new?name="+g+"' style='display:block;color:white;text-decoration:none;padding:16px 4px'>👥 "+g+"</a>" for g in state.get('community_groups',[]))+"</div>"),
 ('updates',lambda:"<div style='padding:18px'><p style='color:#90A4AE'>👁️ شافوا حالتك</p>"+
   ''.join("<div style='padding:12px 4px'>👤 "+n+"</div>" for n in list(contacts)[:5])+"</div>")]:
    if fname in app.view_functions:
        old=app.view_functions[fname]
        def wrap2(old=old,extra=extra):
            h=old()
            return h.replace('</body>',extra()+'</body>') if isinstance(h,str) else h
        app.view_functions[fname]=wrap2
# 4) القوائم
def lists_new():
    body="<div style='padding:18px'><form action='/list_add' style='display:flex;gap:8px'><input name='txt' placeholder='اسم قائمة جديدة...' style='flex:1;padding:14px;border-radius:25px;border:none'><button style='background:#2196F3;color:white;border:none;padding:0 20px;border-radius:25px'>إنشاء</button></form>"
    for l in state.get('lists',[]):
        body+="<div style='padding:16px 4px'>📋 "+l+"</div>"
    return page('القوائم',body+'</div>')
@app.route('/list_add')
def list_add():
    txt=request.args.get('txt','')
    if txt: state.setdefault('lists',[]).append(txt)
    return redirect('/lists')
# 5) النسخ الاحتياطي والأجهزة والدعوة
def backup_new():
    from flask import Response
    data=json.dumps({'msgs':msgs,'contacts':contacts},ensure_ascii=False)
    return Response(data,mimetype='application/json',headers={'Content-Disposition':'attachment;filename=backup.json'})
def devices_new():
    return page('الأجهزة المرتبطة',"<div style='text-align:center;padding:40px 25px'><div style='background:white;color:black;width:200px;height:200px;margin:auto;line-height:200px;font-size:80px;border-radius:16px'>▦</div><p>امسح الرمز من الجهاز التاني لربطو</p><div style='text-align:right;padding:20px'><p>📱 هذا الجهاز</p><p style='color:#90A4AE'>نشط الآن</p></div></div>")
def invite_new():
    return page('دعوة صديق',"<div style='text-align:center;padding:50px 25px'><p style='font-size:50px'>✉️</p><p>شارك رابط التطبيق مع أصحابك</p><br><button onclick=\"navigator.clipboard.writeText(location.origin);alert('اتنسخ الرابط')\" style='background:#2196F3;color:white;border:none;padding:16px 40px;border-radius:25px'>نسخ رابط الدعوة</button></div>")
app.view_functions['backup']=backup_new
app.view_functions['devices']=devices_new
app.view_functions['invite']=invite_new
app.view_functions['lists']=lists_new
for fname in list(app.view_functions):
    if fname in ('static','manifest','icon'): continue
    old=app.view_functions[fname]
    def wrap(old=old):
        h=old()
        if isinstance(h,str) and '</body>' in h:
            h=h.replace('</body>',"""<script>
var favName=new URLSearchParams(location.search).get('name')||'';
document.querySelectorAll('a,div,button,span').forEach(function(el){
  if(el.children.length==0&&el.textContent.includes('المفضلة')){
    var key='fav_'+favName;
    function upd(){el.textContent=localStorage.getItem(key)?'إزالة من المفضلة':'⭐ إضافة إلى المفضلة'}
    upd();
    el.addEventListener('click',function(){
      if(localStorage.getItem(key))localStorage.removeItem(key);
      else localStorage.setItem(key,'1');
      setTimeout(upd,300);
    });
  }
});
</script></body>""")
        return h
    app.view_functions[fname]=wrap
import re
for fname in list(app.view_functions):
    if fname in ('static','manifest','icon'): continue
    old=app.view_functions[fname]
    def wrap(old=old):
        h=old()
        if isinstance(h,str):
            h=re.sub(r"<a[^>]*>[^<]*المفضلة[^<]*</a>",'',h)
            if '</body>' in h:
                h=h.replace('</body>',"""<script>
document.querySelectorAll('a,div,button').forEach(function(el){
  if(el.textContent.includes('المفضلة')&&el.textContent.length<40)el.remove();
});
</script></body>""")
        return h
    app.view_functions[fname]=wrap
if 'favorites' in app.view_functions:
    app.view_functions['favorites']=lambda: redirect('/')
for fname in list(app.view_functions):
    if fname in ('static','manifest','icon'): continue
    old=app.view_functions[fname]
    def wrap(old=old):
        h=old()
        if isinstance(h,str) and '</body>' in h:
            h=h.replace('</body>',"""<script>
Object.keys(localStorage).forEach(function(k){if(k.startsWith('fav_'))localStorage.removeItem(k)});
if(location.pathname=='/'){
  document.querySelectorAll('a,div,span,b').forEach(function(el){
    if(el.children.length==0)el.textContent=el.textContent.replace(/⭐/g,'').trim();
  });
}
</script></body>""")
        return h
    app.view_functions[fname]=wrap
import hashlib,os,smtplib,random,time
from email.message import EmailMessage
T={'ar':{'create':'إنشاء حساب','email':'البريد الإلكتروني','send':'إرسال','code':'اكتب الكود الوصلك في الإيميل','ok':'تأكيد وفتح التطبيق','sent':'أرسلنا ليك كود في إيميلك','bad':'الكود غلط أو انتهى، حاول تاني','fail':'ما قدرنا نرسل الكود، اتأكد من الإيميل وحاول تاني'},'en':{'create':'Create account','email':'Email address','send':'Send','code':'Enter the code sent to your email','ok':'Verify and open app','sent':'We sent a code to your email','bad':'Wrong or expired code, try again','fail':'Could not send the code, check the email and try again'}}
def _lang():
 l=request.args.get('lang') or state.get('lang','ar')
 if l not in T:l='ar'
 state['lang']=l;return l
def _auth_page(err='',step='start'):
 l=_lang();t=T[l];d='rtl' if l=='ar' else 'ltr'
 h="<html dir='"+d+"'><head>"+S+"</head><body style='"+B+"'>"
 h+="<div style='text-align:center;font-size:15px'><a href='/auth?lang=ar&step="+step+"'>العربية</a> | <a href='/auth?lang=en&step="+step+"'>English</a></div>"
 h+="<h1 style='font-size:70px'>💬💬</h1><h1>Akhbarak</h1>"
 if err:h+="<p style='color:#FF8A80'>"+err+"</p>"
 if step=='start':
  h+="<a href='/auth?step=email&lang="+l+"'><button style='width:100%'>"+t['create']+"</button></a>"
 elif step=='email':
  h+="<form method='post' action='/auth'><input name='email' type='email' required placeholder='"+t['email']+"'><button name='mode' value='send' style='width:100%'>"+t['send']+"</button></form>"
 else:
  h+="<p>"+t['sent']+"</p><form method='post' action='/auth'><input name='code' inputmode='numeric' required placeholder='"+t['code']+"'><button name='mode' value='verify' style='width:100%'>"+t['ok']+"</button></form>"
 h+="</body></html>";return h
@app.route('/auth',methods=['GET','POST'])
def auth():
 l=_lang();t=T[l]
 if request.method=='GET':return _auth_page(step=request.args.get('step','start'))
 if request.form.get('mode')=='send':
  email=request.form.get('email','').strip().lower();code=str(random.randint(100000,999999))
  state['otp']=code;state['otp_email']=email;state['otp_time']=time.time()
  try:
   import urllib.request,json
   d=json.dumps({'secret':'x9K7mP2qR8vL4nF6','to':email,'subject':'Akhbarak code','body':'Your Akhbarak code is: '+code}).encode()
   r=urllib.request.Request('https://script.google.com/macros/s/AKfycbxMIbLnpz-Tw_DTAHrqej5NQauV6f4BrcOQyJ9COBUqrzN6KmWKXzl7TeKhVgeQN9E3dg/exec',data=d,headers={'Content-Type':'application/json'})
   urllib.request.urlopen(r,timeout=15).read()
   return _auth_page(step='code')
   m=EmailMessage();m['Subject']='Akhbarak code: '+code;m['From']=os.environ['EMAIL_USER'];m['To']=email
   m.set_content('Your Akhbarak code is: '+code)
   with smtplib.SMTP_SSL('smtp.gmail.com',465,timeout=20) as s:
    s.login(os.environ['EMAIL_USER'],os.environ['EMAIL_PASS'].replace(' ',''))
    s.send_message(m)
  except Exception as e:
   print('MAIL ERROR',e);return _auth_page(t['fail'],'email')
  return _auth_page(step='code')
 if request.form.get('mode')=='verify':
  if request.form.get('code','').strip()!=state.get('otp') or time.time()-state.get('otp_time',0)>600:
   return _auth_page(t['bad'],'code')
  email=state.get('otp_email','');users=state.setdefault('users',{});new=email not in users
  users[email]='otp';state['email']=email;state['otp']=''
  return redirect('/profile' if new else '/chats')
 return _auth_page()
app.view_functions['home']=lambda:_auth_page()
app.view_functions['verify']=lambda:redirect('/')
if False:
    app.run(host='0.0.0.0',port=5000)
import os as _os,random as _rnd,time as _tm,json as _js,urllib.request as _ur
T2={'ar':{'email':'البريد الإلكتروني','send':'إرسال','code':'اكتب الكود الوصلك في الإيميل','ok':'تأكيد','sent':'أرسلنا ليك كود في إيميلك','bad':'الكود غلط أو انتهى، حاول تاني','fail':'ما قدرنا نرسل الكود، اتأكد من الإيميل وحاول تاني'},'en':{'email':'Email address','send':'Send','code':'Enter the code sent to your email','ok':'Verify','sent':'We sent a code to your email','bad':'Wrong or expired code, try again','fail':'Could not send the code, check the email and try again'}}
def _lang2():
 l=request.args.get('lang') or state.get('lang','ar')
 if l not in T2:l='ar'
 state['lang']=l;return l
def _page2(err='',step='email'):
 l=_lang2();t=T2[l];d='rtl' if l=='ar' else 'ltr'
 inp="width:100%;box-sizing:border-box;background:#fff;color:#111;border:0;border-radius:14px;padding:16px;font-size:17px;margin:10px 0;text-align:center"
 btn="width:100%;background:#1E88E5;color:#fff;border:0;border-radius:14px;padding:16px;font-size:18px;font-weight:bold;margin-top:6px"
 h="<html dir='"+d+"'><head>"+S+"</head><body style='"+B+"'>"
 h+="<div style='text-align:center;font-size:15px;margin-bottom:30px'><a style='color:#fff' href='/auth?lang=ar&step="+step+"'>العربية</a> | <a style='color:#fff' href='/auth?lang=en&step="+step+"'>English</a></div>"
 h+="<div style='max-width:420px;margin:auto;text-align:center'><h1 style='font-size:70px;margin:0'>💬💬</h1><h1>Akhbarak</h1>"
 if err:h+="<p style='color:#FF8A80'>"+err+"</p>"
 if step=='code':
  h+="<p>"+t['sent']+"</p><form method='post' action='/auth'><input name='code' inputmode='numeric' required placeholder='"+t['code']+"' style=\""+inp+"\"><button name='mode' value='verify' style=\""+btn+"\">"+t['ok']+"</button></form>"
 else:
  h+="<form method='post' action='/auth'><input name='email' type='email' required placeholder='"+t['email']+"' style=\""+inp+"\"><button name='mode' value='send' style=\""+btn+"\">"+t['send']+"</button></form>"
 return h+"</div></body></html>"
def _send2(email,code):
 sender=_os.environ.get('EMAIL_USER','').strip();key=_os.environ.get('BREVO_API_KEY','').strip()
 data=_js.dumps({'sender':{'name':'Akhbarak','email':sender},'to':[{'email':email}],'subject':'Akhbarak code: '+code,'textContent':'Your Akhbarak code is: '+code}).encode()
 req=_ur.Request('https://api.brevo.com/v3/smtp/email',data=data,headers={'api-key':key,'Content-Type':'application/json','Accept':'application/json'})
 _ur.urlopen(req,timeout=20)
def _auth2():
 l=_lang2();t=T2[l]
 if request.method=='GET':return _page2(step=request.args.get('step','email'))
 if request.form.get('mode')=='send':
  email=request.form.get('email','').strip().lower();code=str(_rnd.randint(100000,999999))
  state['otp']=code;state['otp_email']=email;state['otp_time']=_tm.time()
  try:_send2(email,code)
  except Exception as e:
   print('MAIL ERROR',repr(e),flush=True);return _page2(t['fail'],'email')
  return _page2(step='code')
 if request.form.get('mode')=='verify':
  if request.form.get('code','').strip()!=state.get('otp') or _tm.time()-state.get('otp_time',0)>600:return _page2(t['bad'],'code')
  email=state.get('otp_email','');users=state.setdefault('users',{});new=email not in users
  users[email]='otp';state['email']=email;state['otp']=''
  return redirect('/profile' if new else '/chats')
 return _page2()
app.view_functions['auth']=_auth2
app.view_functions['home']=lambda:_page2()
# ===== تعديلات 1-22 =====
from flask import make_response as _mr
import re as _re
def _auth3():
 r=_auth2()
 if request.method=='POST' and request.form.get('mode')=='verify' and state.get('email'):
  r=_mr(r);r.set_cookie('akhbarak_login',state['email'],max_age=31536000,httponly=True,samesite='Lax')
 return r
def _home3():
 return redirect('/chats') if request.cookies.get('akhbarak_login') else _page2()
@app.route('/logout')
def _logout():
 r=_mr(redirect('/'));r.delete_cookie('akhbarak_login');state.pop('email',None);return r
app.view_functions['auth']=_auth3;app.view_functions['home']=_home3
@app.route('/add_contact')
def _add_contact():
 n=request.args.get('name','').strip();p=_re.sub(r'\D','',request.args.get('phone',''))
 if not n:return redirect('/new')
 contacts.setdefault(n,'');msgs.setdefault(n,[]);state.setdefault('phones',{})[n]=p
 return redirect('/chat_new?name='+n)
_old_new=app.view_functions['new']
def _new2():
 return _old_new().replace("window.location='/chat_new?name='+encodeURIComponent(n.trim())","location.replace('/add_contact?name='+encodeURIComponent(n.trim())+'&phone='+encodeURIComponent(document.querySelectorAll('input')[2].value))")
app.view_functions['new']=_new2
_old_profile=app.view_functions['profile']
def _profile2():
 h=_old_profile()
 return _re.sub(r"<input name='status'[^>]*><br><br>",'',h) if isinstance(h,str) else h
app.view_functions['profile']=_profile2
_old_end=app.view_functions['endcall']
def _end2():
 loc=_old_end().headers.get('Location','/chats')
 return "<script>location.replace('"+loc+"')</script>"
app.view_functions['endcall']=_end2
@app.route('/shop')
def _shop():
 items=[('🛒','سوق الحي'),('👕','ملابس'),('📱','تلفونات وإكسسوارات'),('🏠','أدوات منزلية')]
 b=''.join("<div style='padding:18px;border-bottom:1px solid #162B4A'><b style='font-size:19px'>"+i+" "+t+"</b></div>" for i,t in items)
 return page('التسوق',b)
@app.route('/services')
def _services():
 items=[('🔧','سباكة وكهرباء'),('🚕','مشاوير وتوصيل'),('💈','حلاقة'),('🧹','نظافة'),('📚','دروس'),('🏥','صيدليات وعيادات')]
 b=''.join("<div style='padding:18px;border-bottom:1px solid #162B4A'><b style='font-size:19px'>"+i+" "+t+"</b></div>" for i,t in items)
 return page('خدمات الحي',b)
_INJECT=r"""<script>
(function(){
 document.querySelectorAll("[onclick='history.back()']").forEach(function(e){e.onclick=function(){location.replace('/chats')}});
 document.querySelectorAll('.tick').forEach(function(t){t.textContent='✓';t.style.color='black'});
 var dict={'دردشات':'Chats','تحديثات':'Updates','مجتمعات':'Communities','مكالمات':'Calls','الإعدادات':'Settings','الكل':'All','غير مقروءة':'Unread','المجموعات':'Groups','المفضلة':'Favorites','مؤرشفة':'Archived','الرسالة':'Message','متصل الآن':'Online','جهة اتصال جديدة':'New contact','الاسم الأول':'First name','اسم العائلة':'Last name','حفظ':'Save','مجموعة جديدة':'New group','التسوق':'Shopping','خدمات الحي':'Neighborhood services','معلوماتك':'Your info','اكتب اسمك...':'Your name...','كتم':'Mute','فيديو':'Video','السماعة':'Speaker','إنهاء المكالمة':'End call','المشاركة':'Share','المزيد':'More'};
 function applyLang(l){localStorage.setItem('lang',l);document.documentElement.dir=l=='en'?'ltr':'rtl';
  document.querySelectorAll('a,span,b,div,p,h1,h2,h3,button').forEach(function(e){if(e.children.length)return;var s=e.textContent.trim();
   if(l=='en'&&dict[s]){e.dataset.ar=s;e.textContent=dict[s]}else if(l=='ar'&&e.dataset.ar)e.textContent=e.dataset.ar});
  document.querySelectorAll('input[placeholder]').forEach(function(e){var s=e.placeholder;
   if(l=='en'&&dict[s]){e.dataset.ar=s;e.placeholder=dict[s]}else if(l=='ar'&&e.dataset.ar)e.placeholder=e.dataset.ar});}
 var lb=document.createElement('button');lb.textContent=localStorage.getItem('lang')=='en'?'العربية':'English';
 lb.style='position:fixed;top:8px;left:8px;z-index:999;background:#2196F3;color:#fff;border:0;border-radius:16px;padding:7px 12px';
 lb.onclick=function(){var l=localStorage.getItem('lang')=='en'?'ar':'en';applyLang(l);lb.textContent=l=='en'?'العربية':'English'};
 document.body.appendChild(lb);applyLang(localStorage.getItem('lang')||'ar');
 if(location.pathname=='/chats'){var d=document.createElement('div');d.style='display:flex;gap:8px;padding:0 12px 10px';
  d.innerHTML="<a href='/shop' style='flex:1;text-align:center;background:#162B4A;color:white;padding:12px;border-radius:14px;text-decoration:none'>🛒 التسوق</a><a href='/services' style='flex:1;text-align:center;background:#162B4A;color:white;padding:12px;border-radius:14px;text-decoration:none'>🏘️ خدمات الحي</a>";
  document.body.insertBefore(d,document.body.children[1]);}
 var f=document.getElementById('sendform');
 if(f)f.addEventListener('submit',function(e){if(!navigator.onLine){e.preventDefault();
  var q=JSON.parse(localStorage.getItem('outbox')||'[]');q.push(location.pathname+'?'+new URLSearchParams(new FormData(f)));
  localStorage.setItem('outbox',JSON.stringify(q));alert('النت ضعيف، الرسالة اتحفظت وحتترسل لما يرجع')}});
 window.addEventListener('online',function(){var q=JSON.parse(localStorage.getItem('outbox')||'[]');
  localStorage.removeItem('outbox');q.forEach(function(u){fetch(u)})});
 var cam=document.getElementById('cam');
 if(cam){var facing='user',stream=null;
  window.startCam=function(){navigator.mediaDevices.getUserMedia({video:{facingMode:facing},audio:true})
   .then(function(s){stream=s;cam.srcObject=s})
   .catch(function(e){alert('الكاميرا: '+e.name+' اسمح للكاميرا والمايك من إعدادات المتصفح')})};
  window.flip=function(){facing=facing=='user'?'environment':'user';
   if(stream)stream.getTracks().forEach(function(t){t.stop()});startCam()};
  window.torch=function(){if(!stream)return;var tr=stream.getVideoTracks()[0];
   var caps=tr.getCapabilities?tr.getCapabilities():{};
   if(!caps.torch){alert('الفلاش بيشتغل مع الكاميرا الخلفية في تلفونات بتدعمو');return}
   window._torch=!window._torch;tr.applyConstraints({advanced:[{torch:window._torch}]})};
  startCam();}
 window.addGuest=function(){var n=prompt('اسم أو رقم الضيف');if(n)alert('اتضافت دعوة: '+n)};
 document.querySelectorAll('div').forEach(function(e){var s=e.textContent.trim();
  if(s=='👤➕')e.onclick=window.addGuest;if(s=='🔦')e.onclick=window.torch;if(s=='🔄')e.onclick=window.flip});
})();
</script>"""
@app.after_request
def _inject(r):
    try:
        if r.mimetype=='text/html':
            h=r.get_data(as_text=True)
            if '</body>' in h:
                r.set_data(h.replace('</body>',_INJECT+'</body>'))
    except Exception:
        pass
    return r
def _send2(email,code):
        d=_js.dumps({'secret':'x9K7mP2qR8vL4nF6','to':email,'subject':'Akhbarak code','body':'Your Akhbarak code is: '+code}).encode()
        req=_ur.Request('https://script.google.com/macros/s/AKfycbxMIbLnpz-Tw_DTAHrqej5NQauV6f4BrcOQyJ9COBUqrzN6KmWKXzl7TeKhVgeQN9E3dg/exec',data=d,headers={'Content-Type':'application/json'})
       _ur.urlopen(req,timeout=20).read()  
if __name__=='__main__':
    app.run(host='0.0.0.0',port=int(_os.environ.get('PORT',5000)))
