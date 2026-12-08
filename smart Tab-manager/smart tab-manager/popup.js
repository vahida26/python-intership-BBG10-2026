let allTabs = [];
let selectedSession = null;

// ---------- START ----------
document.addEventListener("DOMContentLoaded", () => {
  showTabs();
  showSessions();

  // TOP 4 BUTTONS
  document.getElementById("showBtn").addEventListener("click", showTabs);
  document.getElementById("groupBtn").addEventListener("click", groupTabs);
  document.getElementById("dupBtn").addEventListener("click", findDuplicates);
  document.getElementById("closeBtn").addEventListener("click", closeSelected);

  // BOTTOM BUTTONS
  document.getElementById("saveBtn").addEventListener("click", saveSession);
  document.getElementById("restoreSelectedBtn").addEventListener("click", restoreSelected);

  // PREVIEW / DELETE - Event Delegation (onclick use nathi karyo, etle 100% work thase)
  document.getElementById("sessions").addEventListener("click", (e) => {
    let previewBtn = e.target.closest(".preview-btn");
    let deleteBtn = e.target.closest(".delete-btn");
    if (previewBtn) {
      previewSession(parseInt(previewBtn.dataset.index));
    }
    if (deleteBtn) {
      deleteSession(parseInt(deleteBtn.dataset.index));
    }
  });
});

// ---------- HELPERS ----------
function normalizeUrl(url) {
  try {
    let u = new URL(url);
    let host = u.hostname.replace(/^www\./, "").toLowerCase();
    let path = u.pathname.replace(/\/$/, "");
    return host + path + u.search;
  } catch (e) { return url; }
}

function getCategory(url) {
  try {
    let host = new URL(url).hostname.replace(/^www\./, "");
    if (host.includes("youtube.com") || host.includes("netflix.com")) return "Entertainment";
    if (host.includes("github.com") || host.includes("stackoverflow.com")) return "Work";
    if (host.includes("amazon") || host.includes("flipkart")) return "Shopping";
    return host;
  } catch (e) { return "Other"; }
}

// ---------- 1. SHOW TAB ----------
async function showTabs() {
  let tabs = await chrome.tabs.query({ currentWindow: true });
  tabs = tabs.filter(t => !t.incognito);
  allTabs = tabs;
  let box = document.getElementById("tabList");
  box.innerHTML = "";
  if (tabs.length === 0) {
    box.innerHTML = "<div class='row'>No tabs open</div>";
    return;
  }
  tabs.forEach(t => {
    let cat = getCategory(t.url);
    let pinLabel = t.pinned ? " [PINNED - Will Not Close/Group]" : "";
    box.innerHTML += `
      <div class="row">
        <input type="checkbox" class="tab-check" value="${t.id}" ${t.pinned ? "" : "checked"}>
        <b>[${cat}]</b> ${t.title ? t.title.substring(0, 40) : t.url}${pinLabel}
      </div>`;
  });
}

// ---------- 2. SAVE SESSION ----------
async function saveSession() {
  let name = document.getElementById("sessionName").value.trim();
  if (!name) { alert("Please enter a Session Name first!"); return; }
  let checked = [...document.querySelectorAll(".tab-check:checked")].map(c => parseInt(c.value));
  let tabsToSave = allTabs.filter(t => checked.includes(t.id));
  if (tabsToSave.length === 0) { alert("No tab selected!"); return; }
  let data = tabsToSave.map(t => ({ title: t.title, url: t.url }));
  let res = await chrome.storage.local.get(["sessions"]);
  let all = res.sessions || [];
  all.push({ name: name, tabs: data, savedAt: new Date().toISOString() });
  await chrome.storage.local.set({ sessions: all });
  document.getElementById("sessionName").value = "";
  alert("Session Saved! - " + name);
  showSessions();
}

// ---------- 3. SHOW SAVED SESSIONS ----------
async function showSessions() {
  let res = await chrome.storage.local.get(["sessions"]);
  let all = res.sessions || [];
  let box = document.getElementById("sessions");
  box.innerHTML = "";
  if (all.length === 0) {
    box.innerHTML = "<div class='row'>No session saved yet</div>";
    return;
  }
  all.forEach((s, i) => {
    box.innerHTML += `
      <div class="session-row">
        <b>${s.name} - ${s.tabs.length} tabs</b>
        <button class="small-btn preview-btn" data-index="${i}">Preview</button>
        <button class="small-btn delete-btn" data-index="${i}">Delete</button>
      </div>`;
  });
}

// ---------- 4. PREVIEW ----------
async function previewSession(index) {
  let res = await chrome.storage.local.get(["sessions"]);
  let all = res.sessions || [];
  selectedSession = all[index];
  if (!selectedSession) return;
  let box = document.getElementById("restoreBox");
  box.innerHTML = `<b>${selectedSession.name}</b><br>`;
  selectedSession.tabs.forEach((t, i) => {
    box.innerHTML += `
      <div class="row">
        <input type="checkbox" class="restore-check" value="${i}" checked>
        ${t.title ? t.title.substring(0, 45) : t.url}<br><small>${t.url}</small>
      </div>`;
  });
}

// ---------- 5. DELETE ----------
async function deleteSession(index) {
  if (!confirm("Do you want to delete this session?")) return;
  let res = await chrome.storage.local.get(["sessions"]);
  let all = res.sessions || [];
  all.splice(index, 1);
  await chrome.storage.local.set({ sessions: all });
  document.getElementById("restoreBox").innerHTML = "";
  selectedSession = null;
  showSessions();
}

// ---------- 6. RESTORE SELECTED ----------
async function restoreSelected() {
  if (!selectedSession) { alert("Please click Preview on a session first!"); return; }
  let checked = [...document.querySelectorAll(".restore-check:checked")].map(c => parseInt(c.value));
  if (checked.length === 0) { alert("No tab selected for restore!"); return; }
  let failed = [];
  for (let i of checked) {
    try {
      await chrome.tabs.create({ url: selectedSession.tabs[i].url });
    } catch (e) { failed.push(selectedSession.tabs[i].url); }
  }
  if (failed.length > 0) alert("Could not restore:\n" + failed.join("\n"));
  else alert("Restored Successfully!");
  showTabs();
}

// ---------- 7. GROUP TABS ----------
async function groupTabs() {
  if (allTabs.length === 0) await showTabs();
  let done = [];
  let box = document.getElementById("groupList");
  if (box) box.innerHTML = "";
  for (let t of allTabs) {
    if (t.pinned) continue;
    let cat = getCategory(t.url);
    if (done.includes(cat)) continue;
    done.push(cat);
    let same = allTabs.filter(t2 => !t2.pinned && getCategory(t2.url) === cat).map(t2 => t2.id);
    if (same.length === 0) continue;
    let gid = await chrome.tabs.group({ tabIds: same });
    await chrome.tabGroups.update(gid, { title: cat });
    if (box) box.innerHTML += `<div class="row">${cat} - ${same.length} tabs</div>`;
  }
  alert("Groups Created Successfully!");
}

// ---------- 8. FIND DUPLICATES ----------
async function findDuplicates() {
  if (allTabs.length === 0) await showTabs();
  let seen = {};
  let dups = [];
  for (let t of allTabs) {
    let n = normalizeUrl(t.url);
    if (seen[n]) dups.push(t);
    else seen[n] = true;
  }
  let box = document.getElementById("result");
  if (dups.length === 0) box.innerHTML = "No Duplicate Tabs Found!";
  else box.innerHTML = `Duplicate Tabs: ${dups.length} (Not closed automatically)<br>` + dups.map(t => `• ${t.title} - ${t.url}`).join("<br>");
  box.classList.add("show");
}

// ---------- 9. CLOSE TAB ----------
async function closeSelected() {
  let checked = [...document.querySelectorAll(".tab-check:checked")].map(c => parseInt(c.value));
  let toClose = checked.filter(id => {
    let t = allTabs.find(x => x.id === id);
    return t && !t.pinned;
  });
  if (toClose.length === 0) { alert("Please select a non-pinned tab to close!"); return; }
  if (!confirm("Close " + toClose.length + " tabs? Pinned tabs will NOT be closed.")) return;
  await chrome.tabs.remove(toClose);
  alert("Tabs Closed!");
  showTabs();
}