/* AHM Router Manager — searchable bilingual device and capability catalog. */
(() => {
  const fa = () => document.documentElement.lang !== "en";
  const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  let catalog = [], capabilities = [], filter = "";
  const labels = {
    fa: {title:"کاتالوگ دستگاه‌ها و نقشه قابلیت‌ها",desc:"فهرست مدل‌های ثبت‌شده و وضعیت واقعی پیاده‌سازی قابلیت‌ها.",search:"جست‌وجوی برند یا مدل…",models:"مدل ثبت‌شده",features:"قابلیت‌های پنل",simstatus:"فقط شبیه‌ساز",docstatus:"فقط کاتالوگ / مستندات",planned:"در نقشه راه",notverified:"سخت‌افزار تأیید نشده",guide:"راهنمای مدل",notice:"فهرست کاتالوگ به معنی پشتیبانی سخت‌افزاری نیست. فقط سه مدل ایرانسل شبیه‌ساز دارند؛ هیچ دستگاه واقعی به این صفحه متصل نمی‌شود."},
    en: {title:"Device catalog & capability roadmap",desc:"Registered model list and honest implementation status for each capability.",search:"Search brand or model…",models:"Registered models",features:"Dashboard capabilities",simstatus:"Simulator only",docstatus:"Catalog / docs only",planned:"Planned",notverified:"Hardware not verified",guide:"Model guide",notice:"Catalog listing does not mean hardware support. Only three Irancell models have simulator profiles; this page does not connect to physical devices."}
  };
  const tr = key => labels[fa()?"fa":"en"][key];
  async function load() {
    try {
      const [a,b] = await Promise.all([fetch("/api/catalog").then(r=>r.json()),fetch("/api/capabilities").then(r=>r.json())]);
      catalog=a.models||[]; capabilities=b.capabilities||[]; injectButton();
    } catch (e) { console.error("AHM catalog unavailable",e); }
  }
  function injectButton() {
    const nav=document.querySelector("#tabs"); if (!nav) return;
    if (!nav.querySelector("[data-ahm-catalog]")) {
      const button=document.createElement("button"); button.dataset.ahmCatalog="1";
      button.textContent=fa()?"کاتالوگ و قابلیت‌ها":"Catalog & features"; nav.append(button);
    }
  }
  function render() {
    const content=document.querySelector("#content"); if (!content) return;
    const visible=catalog.filter(x=>!filter || (x.brand+" "+x.model).toLowerCase().includes(filter.toLowerCase()));
    content.innerHTML = `
      <article class="panel catalog-panel"><h2>${tr("title")}</h2><p class="catalog-desc">${tr("desc")}</p>
        <div class="catalog-tools"><input id="ahm-catalog-search" type="search" placeholder="${tr("search")}" value="${esc(filter)}"><span>${visible.length} / ${catalog.length} ${tr("models")}</span></div>
        <div class="catalog-grid">${visible.map(x=>`
          <div class="catalog-card"><div class="catalog-card-top"><b>${esc(x.brand)}</b><span class="status ${x.status}">${x.status==="simulator-only"?tr("simstatus"):tr("docstatus")}</span></div>
          <strong>${esc(x.model)}</strong><small>${esc(x.id)}</small><p>${tr("notverified")}</p>
          <a href="https://github.com/amirhossin1395/AHM-Router-Manager/blob/main/${esc(x.guide)}" target="_blank" rel="noopener">${tr("guide")} ↗</a></div>`).join("")}</div>
        <div class="catalog-notice">${tr("notice")}</div></article>
      <article class="panel"><h2>${tr("features")}</h2><div class="capability-grid">${capabilities.map(x=>`
        <div class="capability"><span>${fa()?esc(x.name_fa):esc(x.name)}</span><b class="status ${x.status}">${x.status==="simulator"?tr("simstatus"):tr(x.status==="planned"?"planned":"docstatus")}</b></div>`).join("")}</div></article>`;
    document.querySelector("#ahm-catalog-search").addEventListener("input",e=>{filter=e.target.value;render();const el=document.querySelector("#ahm-catalog-search");el.focus();el.setSelectionRange(filter.length,filter.length);});
  }
  document.addEventListener("click", e=>{
    const button=e.target.closest("[data-ahm-catalog]"); if (!button) return;
    e.preventDefault(); e.stopImmediatePropagation();
    document.querySelectorAll("#tabs button").forEach(x=>x.classList.toggle("active",x===button)); render();
  },true);
  new MutationObserver(injectButton).observe(document.documentElement,{childList:true,subtree:true});
  document.addEventListener("click",e=>{if(e.target.closest("#lang"))setTimeout(()=>{injectButton();if(document.querySelector(".catalog-panel"))render();},0);});
  load();
})();
