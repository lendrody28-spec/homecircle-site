/* Families pages: share. Quick exit lives in site.js (no Escape binding). No tracking. */
(function(){
  var s=document.getElementById("fam-share"), st=document.getElementById("fam-share-status");
  if(s) s.addEventListener("click", function(){
    var url=location.href.split("#")[0];
    if(navigator.share){ navigator.share({title:document.title,url:url}).catch(function(){}); return; }
    if(navigator.clipboard){ navigator.clipboard.writeText(url).then(function(){st.textContent="Link copied.";},function(){st.textContent=url;}); }
    else st.textContent=url;
  });
})();
