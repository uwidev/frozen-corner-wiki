(function(){
  // ---- theme ----
  var root=document.documentElement;
  var saved=localStorage.getItem('wiki-theme');
  if(saved) root.dataset.theme=saved;
  else if(window.matchMedia('(prefers-color-scheme: dark)').matches) root.dataset.theme='dark';
  window.toggleTheme=function(){
    var next=root.dataset.theme==='dark'?'light':'dark';
    root.dataset.theme=next; localStorage.setItem('wiki-theme',next);
  };

  // ---- mobile sidebar ----
  var sidebar=document.querySelector('.sidebar');
  var menuBtn=document.getElementById('menu-btn');
  if(sidebar&&menuBtn){
    var backdrop=document.createElement('div');
    backdrop.className='nav-backdrop';
    backdrop.setAttribute('aria-hidden','true');
    document.body.appendChild(backdrop);
    function setMenu(open){
      sidebar.classList.toggle('open',open);
      document.body.classList.toggle('nav-open',open);
      menuBtn.setAttribute('aria-expanded',open?'true':'false');
      menuBtn.setAttribute('aria-label',open?'Close navigation':'Open navigation');
      menuBtn.textContent=open?'✕':'☰';
    }
    window.toggleMenu=function(){setMenu(!sidebar.classList.contains('open'));};
    menuBtn.setAttribute('aria-expanded','false');
    backdrop.addEventListener('click',function(){setMenu(false);});
    sidebar.addEventListener('click',function(e){
      if(e.target.closest&&e.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown',function(e){
      if(e.key==='Escape'&&sidebar.classList.contains('open')){setMenu(false);menuBtn.focus();}
    });
    var mobile=window.matchMedia('(max-width:820px)');
    var onResize=function(){if(!mobile.matches) setMenu(false);};
    if(mobile.addEventListener) mobile.addEventListener('change',onResize);
    else if(mobile.addListener) mobile.addListener(onResize);
  }

  // ---- collapsible nav sections ----
  var navGroups=[].slice.call(document.querySelectorAll('.nav-group'));
  var currentGroup=null;
  navGroups.forEach(function(g){
    if(g.querySelector('a.current')||g.dataset.current==='true') currentGroup=g;
  });
  var storedGroup=null;
  try{storedGroup=localStorage.getItem('wiki-nav-open');}catch(e){}
  navGroups.forEach(function(g){
    var key=g.dataset.group||'';
    g.open=(g===currentGroup)||(!currentGroup&&storedGroup===key);
    g.addEventListener('toggle',function(){
      if(!g.open) return;
      navGroups.forEach(function(other){if(other!==g&&other.open) other.open=false;});
      try{localStorage.setItem('wiki-nav-open',key);}catch(e){}
    });
  });
  var nav=document.querySelector('.nav-scroll');
  var currentLink=document.querySelector('.nav a.current');
  var navTarget=currentLink||currentGroup;
  if(nav&&navTarget){
    var navTop=nav.getBoundingClientRect().top;
    var top=navTarget.getBoundingClientRect().top-navTop+nav.scrollTop;
    var bottom=top+navTarget.getBoundingClientRect().height;
    if(top<nav.scrollTop+8||bottom>nav.scrollTop+nav.clientHeight-8){
      nav.scrollTop=Math.max(0,top-8);
    }
  }

  // ---- search ----
  var input=document.getElementById('q');
  var box=document.getElementById('results');
  if(!input||!box) return;
  var base=document.body.dataset.base||'';
  var index=null;

  function load(){
    if(index) return Promise.resolve(index);
    return fetch(base+'search-index.json').then(function(r){return r.json();}).then(function(d){index=d;return d;});
  }
  function esc(s){return s.replace(/[&<>"]/g,function(c){return({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c];});}
  function score(doc,terms){
    var s=0, t=doc.t.toLowerCase(), b=doc.b.toLowerCase();
    for(var i=0;i<terms.length;i++){
      var term=terms[i];
      if(t.indexOf(term)>=0) s+=12;
      if(doc.p.toLowerCase().indexOf(term)>=0) s+=4;
      var idx=b.indexOf(term), hits=0;
      while(idx>=0 && hits<8){hits++; idx=b.indexOf(term,idx+term.length);}
      s+=hits;
    }
    return s;
  }
  function snippet(body,terms){
    var low=body.toLowerCase(), at=-1;
    for(var i=0;i<terms.length;i++){var p=low.indexOf(terms[i]); if(p>=0&&(at<0||p<at)) at=p;}
    if(at<0) at=0;
    var start=Math.max(0,at-50);
    var out=body.slice(start,start+170).trim();
    return (start>0?'… ':'')+esc(out)+(start+170<body.length?' …':'');
  }
  function render(terms){
    if(!terms.length){box.classList.remove('open');box.innerHTML='';return;}
    var hits=(index||[]).map(function(d){return {d:d,s:score(d,terms)};})
      .filter(function(x){return x.s>0;})
      .sort(function(a,b){return b.s-a.s;})
      .slice(0,9);
    box.innerHTML = hits.length
      ? hits.map(function(h){
          return '<a href="'+base+h.d.p+'"><div class="r-title">'+esc(h.d.t)+'</div>'+
            '<div class="r-path">'+esc(h.d.p.replace(/\.html$/,''))+'</div>'+
            '<div class="r-snip">'+snippet(h.d.b,terms)+'</div></a>';
        }).join('')
      : '<div class="empty">No page matches “'+esc(terms.join(' '))+'”.</div>';
    box.classList.add('open');
  }
  var timer;
  input.addEventListener('input',function(){
    clearTimeout(timer);
    var v=input.value.trim().toLowerCase();
    if(!v){index=index||null;box.classList.remove('open');box.innerHTML='';return;}
    var terms=v.split(/\s+/).filter(Boolean);
    timer=setTimeout(function(){load().then(function(){render(terms);});},90);
  });
  input.addEventListener('focus',function(){load();});
  document.addEventListener('click',function(e){
    if(!box.contains(e.target)&&e.target!==input) box.classList.remove('open');
  });
  document.addEventListener('keydown',function(e){
    if((e.key==='/'||((e.metaKey||e.ctrlKey)&&e.key==='k'))&&document.activeElement!==input){
      e.preventDefault(); input.focus(); input.select();
    }
    if(e.key==='Escape'){input.blur(); box.classList.remove('open');}
  });

  // ---- toc scrollspy ----
  var rail=document.querySelector('.toc-rail');
  if(rail){
    var links=[].slice.call(rail.querySelectorAll('a'));
    var targets=links.map(function(a){return document.getElementById(decodeURIComponent(a.hash.slice(1)));}).filter(Boolean);
    function sync(){
      var best=null;
      for(var i=0;i<targets.length;i++){
        if(targets[i].getBoundingClientRect().top<=120) best=targets[i];
      }
      links.forEach(function(a){a.classList.toggle('active', best&&a.hash.slice(1)===best.id);});
    }
    document.addEventListener('scroll',sync,{passive:true}); sync();
  }
})();
