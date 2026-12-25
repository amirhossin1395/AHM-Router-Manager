/* AHM Router Manager — searchable bilingual device and capability catalog. */
(() => {
  const fa = () => document.documentElement.lang !== "en";
  const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  let catalog = [], capabilities = [], filter = "";
  const labels = {
    fa: {title:"کاتالوگ دستگاه‌ها و نقشه قابلیت‌ها",desc:"فهرست مدل‌ها، کد آداپتور اختصاصی و وضعیت پیاده‌سازی.",search:"جست‌وجوی برند یا مدل…",models:"مدل ثبت‌شده",hardware:"اطلاعات سخت‌افزاری منتشرشده",unknownHardware:"اطلاعات رسمی هنوز بررسی نشده",hardwareSource:"منبع سازنده",features:"قابلیت‌های پنل",simstatus:"شبیه‌ساز عمومی",dedicated:"شبیه‌ساز اختصاصی",planned:"در نقشه راه",notverified:"سخت‌افزار تأیید نشده",guide:"راهنمای مدل",code:"کد مدل",notice:"برای هر مدل پوشه و فایل adapter.py اختصاصی وجود دارد. کدهای فعلی برای مدل‌های عمومی فقط نقطه شروع امن هستند و به مودم واقعی وصل نمی‌شوند."},
    en: {title:"Device catalog & capability roadmap",desc:"Model list, dedicated adapter source and implementation status.",search:"Search brand or model…",models:"Registered models",hardware:"Published hardware specifications",unknownHardware:"Manufacturer specifications not researched yet",hardwareSource:"Manufacturer source",features:"Dashboard capabilities",simstatus:"Generic simulator",dedicated:"Dedicated simulator",planned:"Planned",notverified:"Hardware not verified",guide:"Model guide",code:"Model code",notice:"Every model has its own folder and adapter.py entry. Generic model files are safe starting points only and do not connect to physical routers."}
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
  function hardwareFacts(h) {
    if (!h || !h.manufacturer_specs_found) return `<p class="hardware-unknown">${tr("unknownHardware")}</p>`;
    const s=h.specs||{};
    const facts=[["CPU",s.cpu],["RAM",s.ram_mb ? `${s.ram_mb} MB` : null],["Flash",s.flash_mb ? `${s.flash_mb} MB` : (s.flash_gb ? `${s.flash_gb} GB` : null)],["Wi-Fi",s.wifi_class || s.wifi_standard],["Wi-Fi speed",s.wifi_max_theoretical_mbps ? JSON.stringify(s.wifi_max_theoretical_mbps) : null],["LTE/5G",s.cellular],["LTE bands",s.cellular_bands],["Ethernet",s.ethernet],["USB",s.usb],["SIM",s.sim],["Antennas",s.antennas],["SFP",s.sfp],["PoE",s.poe],["Storage",s.ssd_gb ? `${s.ssd_gb} GB SSD` : null]] .filter(x=>x[1]!==undefined && x[1]!==null).slice(0,6);
    return `<p class="hardware-label">${tr("hardware")}</p><ul class="hardware-facts">${facts.map(x=>`<li><b>${esc(x[0])}:</b> ${esc(x[1])}</li>`).join("")}</ul><a href="${esc(h.source_url)}" target="_blank" rel="noopener">${tr("hardwareSource")}</a><small> · ${esc(h.hardware_revision_note || "Verify exact hardware revision")}</small>`;
  }
  function render() {
    const content=document.querySelector("#content"); if (!content) return;
    const visible=catalog.filter(x=>!filter || (x.brand+" "+x.model).toLowerCase().includes(filter.toLowerCase()));
    content.innerHTML = `
      <article class="panel catalog-panel"><h2>${tr("title")}</h2><p class="catalog-desc">${tr("desc")}</p>
        <div class="catalog-tools"><input id="ahm-catalog-search" type="search" placeholder="${tr("search")}" value="${esc(filter)}"><span>${visible.length} / ${catalog.length} ${tr("models")}</span></div>
        <div class="catalog-grid">${visible.map(x=>`
          <div class="catalog-card"><div class="catalog-card-top"><b>${esc(x.brand)}</b><span class="status ${x.status}">${x.status==="simulated-dedicated"?tr("dedicated"):tr("simstatus")}</span></div>
          <strong>${esc(x.model)}</strong><small>${esc(x.id)}</small><p>${tr("notverified")}</p>${hardwareFacts(x.hardware)}
          <div class="model-links"><a href="https://github.com/amirhossin1395/AHM-Router-Manager/blob/main/${esc(x.guide)}" target="_blank" rel="noopener">${tr("guide")}</a><a href="https://github.com/amirhossin1395/AHM-Router-Manager/blob/main/${esc(x.adapter)}" target="_blank" rel="noopener">${tr("code")}</a></div></div>`).join("")}</div>
        <div class="catalog-notice">${tr("notice")}</div></article>
      <article class="panel"><h2>${tr("features")}</h2><div class="capability-grid">${capabilities.map(x=>`
        <div class="capability"><span>${fa()?esc(x.name_fa):esc(x.name)}</span><b class="status ${x.status}">${x.status==="simulator"?tr("simstatus"):tr("planned")}</b></div>`).join("")}</div></article>`;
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
