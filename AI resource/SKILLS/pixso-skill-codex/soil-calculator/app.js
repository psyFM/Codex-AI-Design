"use strict";

const types = [
  { short: "УЩзагр", title: "Ущерб от загрязнения почвы", amount: 41044.07 },
  { short: "УЩотх", title: "Ущерб от размещения отходов", amount: 123132.21 },
  { short: "УЩперекр", title: "Ущерб от перекрытия почвы", amount: 100000 },
  { short: "УЩсн", title: "Ущерб от снятия плодородного слоя почвы", amount: 100000 },
  { short: "УЩуничт", title: "Ущерб от уничтожения плодородного слоя почвы", amount: 100000 },
];
const landOptions = ["Земли особо охраняемых природных территорий", "Сельскохозяйственные угодья", "Земли населенных пунктов", "Земли лесного фонда"];
const soilOptions = ["Тундровая зона", "Лесная зона", "Лесостепная и степная зоны", "Полупустынная и пустынная зоны"];
const wasteOptions = ["I класс — чрезвычайно опасные отходы", "II класс — высокоопасные отходы", "III класс — умеренно опасные отходы", "IV класс — малоопасные отходы", "V класс — практически неопасные отходы"];
const substanceOptions = ["Нефтепродукты", "Свинец", "Кадмий", "Медь", "Никель", "Цинк"];
const money = new Intl.NumberFormat("ru-RU", { style: "currency", currency: "RUB" });
const decimal = new Intl.NumberFormat("ru-RU", { maximumFractionDigits: 4 });
const ratioFormat = new Intl.NumberFormat("ru-RU", { minimumFractionDigits: 4, maximumFractionDigits: 4 });
const byId = id => document.getElementById(id);
const editor = byId("editor");
const confirm = byId("confirm");
let typeIndex = 0;
let view = "current";
let groups = makeGroups();

function makeGroups() {
  return types.map((_, index) => ({ active: 0, sequence: 1, records: [makeRecord(index, 1)] }));
}

function makeSubstance() {
  return { name: "", samples: [{ actual: "", norm: "" }] };
}

function makeRecord(index, number) {
  return {
    name: (index === 1 ? "Отход " : "Участок ") + number,
    values: { fertile: true },
    substances: index === 0 ? [makeSubstance()] : [],
    submitted: false,
    result: null,
  };
}

function escapeHtml(value = "") {
  return String(value).replace(/[&<>"']/g, character => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[character]);
}

function icon(name) {
  return '<img src="assets/' + name + '.svg" alt="">';
}

function current() {
  const group = groups[typeIndex];
  return group.records[group.active];
}

function isPositive(value) {
  const number = Number(value);
  return Number.isFinite(number) && number > 0;
}

function isMissing(record, key, numeric) {
  return record.submitted && (numeric ? !isPositive(record.values[key]) : !record.values[key]);
}

function numericInput(key, unit, value, invalid, label, disabled = false) {
  return `<span class="unit"><span>${unit}</span><input aria-label="${label}" type="number" min="0" step="any" data-field="${key}" value="${escapeHtml(value)}" placeholder="Ввести значение" ${invalid ? 'class="invalid" aria-invalid="true"' : ""} ${disabled ? "disabled" : ""}></span>`;
}

function selectInput(key, options, value, invalid, label, placeholder = "Выбрать") {
  return `<select aria-label="${label}" data-field="${key}" ${invalid ? 'class="invalid" aria-invalid="true"' : ""}><option value="">${placeholder}</option>${options.map(option =>
    `<option ${value === option ? "selected" : ""}>${escapeHtml(option)}</option>`).join("")}</select>`;
}

function coefficient(label, value = "—") {
  return `<span class="coefficient"><span>${label}</span><span>${value}</span></span>`;
}

function numberField(record, key, label, unit, required = true, coeff = "", enabled = true) {
  const input = numericInput(key, unit, record.values[key], required && enabled && isMissing(record, key, true), label, !enabled);
  return `<label class="field"><span>${label}${required && enabled ? ' <span class="req">*</span>' : ""}</span>
    ${coeff ? `<span class="with-coeff">${input}${coefficient(coeff)}</span>` : input}</label>`;
}

function selectField(record, key, label, list, coeff) {
  return `<label class="field"><span>${label} <span class="req">*</span></span><span class="with-coeff">
    ${selectInput(key, list, record.values[key], isMissing(record, key, false), label)}${coefficient(coeff)}</span></label>`;
}

function mean(list) {
  return list.length ? list.reduce((sum, value) => sum + value, 0) / list.length : 0;
}

function measures(substance) {
  const samples = substance.samples.filter(sample => isPositive(sample.actual) && isPositive(sample.norm));
  const actual = mean(samples.map(sample => Number(sample.actual)));
  const norm = mean(samples.map(sample => Number(sample.norm)));
  return { actual, norm, ratio: norm ? actual / norm : 0 };
}

function metrics(record) {
  return record.substances.map(measures);
}

function renderMetrics(record) {
  const values = metrics(record);
  byId("ratio").textContent = ratioFormat.format(values.reduce((sum, entry) => sum + entry.ratio, 0));
  byId("metrics").innerHTML = values.map((entry, index) => `
    <tr><th scope="row">C_${index + 1}</th><td>${decimal.format(entry.ratio)}</td></tr>
    <tr><th scope="row">X${index + 1}_Среднее</th><td>${decimal.format(entry.actual)}</td></tr>
    <tr><th scope="row">Xн${index + 1}_Среднее</th><td>${decimal.format(entry.norm)}</td></tr>`).join("");
  editor.querySelectorAll("[data-ratio]").forEach(element => {
    const [sub, sampleIndex] = element.dataset.ratio.split(":").map(Number);
    const sample = record.substances[sub].samples[sampleIndex];
    element.textContent = isPositive(sample.norm) ? decimal.format(Number(sample.actual) / Number(sample.norm)) : "0";
  });
}

function renderSubstances(record) {
  return `<div class="row"><label class="field">Степень загрязнения (СЗ)<output class="output">—</output></label>
    <label class="field">Соотношение (C) фактического загрязнения (Xi) к нормативу качества (Xн)<output class="output" id="ratio"></output></label></div>
    <p class="hint">Показатель C обновляется по значениям проб.</p>
    <table class="metrics" aria-label="Показатели по веществам"><tbody id="metrics"></tbody></table>
    <div class="section-head"><h3>Вещества</h3><button class="icon" data-action="add-substance">${icon("OutlinePlusOutline")} Добавить вещество</button></div>
    <div class="substances">${record.substances.map((substance, sub) => `
      <div class="substance">
        <div class="substance-head">${selectInput("sub:" + sub, substanceOptions, substance.name, record.submitted && !substance.name, "Вещество " + (sub + 1), "Вещество " + (sub + 1))}
          <button class="icon" data-action="remove-substance" data-index="${sub}" aria-label="Удалить вещество ${sub + 1}">${icon("OutlineDeleteOutline")}</button></div>
        <div class="samples">${substance.samples.map((sample, index) => `
          <section class="sample"><p>Проба ${index + 1}</p>
            <div class="field">C_${sub + 1}<output class="output" data-ratio="${sub}:${index}"></output></div>
            <label class="field"><span><span class="req">*</span> X${sub + 1}_Среднее</span>${numericInput("sample:" + sub + ":" + index + ":actual", "мг/кг", sample.actual, record.submitted && !isPositive(sample.actual), "Фактическая концентрация, проба " + (index + 1))}</label>
            <label class="field"><span><span class="req">*</span> Xн${sub + 1}</span>${numericInput("sample:" + sub + ":" + index + ":norm", "мг/кг", sample.norm, record.submitted && !isPositive(sample.norm), "Норматив, проба " + (index + 1))}</label>
            ${substance.samples.length > 1 ? `<button class="icon" data-action="remove-sample" data-index="${sub}:${index}">${icon("OutlineDeleteOutline")} Удалить пробу</button>` : ""}
          </section>`).join("")}
          <button class="add-sample icon" data-action="add-sample" data-index="${sub}">${icon("OutlinePlusOutline")} Добавить пробу</button></div>
      </div>`).join("")}</div>`;
}

function renderFields(record) {
  const isWaste = typeIndex === 1;
  const isPollution = typeIndex === 0;
  const area = numberField(record, "area", typeIndex === 3 ? "Площадь нарушенного участка (S)" : "Площадь загрязненного участка (S)", "м²");
  return `<div class="fields">
    ${isWaste ? `<div class="row">${numberField(record, "density", "Плотность (Pi)", "т/м³", false)}${numberField(record, "volume", "Объем (Vi)", "м³", false)}${numberField(record, "mass", "Масса (Mi)", "т")}</div>`
    : `<div class="row">${area}${isPollution ? numberField(record, "depth", "Глубина загрязнения (Кг)", "см", true, "Кг") : ""}</div>`}
    ${selectField(record, "land", "Используемые земли (Кисп)", landOptions, "Кисп")}
    ${isWaste ? selectField(record, "waste", "Класс опасности вида отхода (Тотх)", wasteOptions, "Тотх") : selectField(record, "soil", "Приуроченность участка распространения почв (Тх)", soilOptions, "Тх")}
    ${isWaste ? `<label><input type="checkbox" data-field="municipal" ${record.values.municipal ? "checked" : ""}> ТКО</label>` : ""}
    <div class="field">
      <label>Мощность плодородного слоя почв (Кмпс)${record.values.fertile ? ' <span class="req">*</span>' : ""}
        <input type="checkbox" role="switch" aria-label="Учитывать мощность плодородного слоя" data-field="fertile" ${record.values.fertile ? "checked" : ""}></label>
      <span class="with-coeff">${numericInput("thickness", "см", record.values.thickness, record.values.fertile && isMissing(record, "thickness", true), "Мощность плодородного слоя почв", !record.values.fertile)}${coefficient("Кмпс")}</span>
    </div>
  </div>`;
}

function renderEditor() {
  const group = groups[typeIndex];
  const record = current();
  const kind = typeIndex === 1 ? "отход" : "участок";
  editor.innerHTML = `
    <div class="editor-heading"><h2>${types[typeIndex].title}</h2><button class="icon" data-action="add-record">${icon("OutlinePlusOutline")} Добавить ${kind}</button></div>
    <div class="record-tabs" aria-label="Записи">${group.records.map((item, index) => `
      <span class="${group.active === index ? "active" : ""}">
        <button data-action="select-record" data-index="${index}" aria-pressed="${group.active === index}">${escapeHtml(item.name || "Без названия")}</button>
        ${group.records.length > 1 ? `<button class="icon" data-action="remove-record" data-index="${index}" aria-label="Удалить запись: ${escapeHtml(item.name)}">${icon("SizeLargeTypePrimaryEffectLightStateDefault")}</button>` : ""}
      </span>`).join("")}</div>
    <div class="record">
      <div class="name"><label for="record-name">Название</label><input id="record-name" data-field="name" value="${escapeHtml(record.name)}"><button class="icon" data-action="duplicate" aria-label="Дублировать запись">${icon("OutlineDuplicateOutline")}</button></div>
      ${renderFields(record)}
      ${record.submitted && !valid(record) ? '<p class="error" role="alert">Заполните обязательные поля и укажите значения больше нуля.</p>' : ""}
      ${typeIndex === 0 ? renderSubstances(record) : ""}
    </div>`;
  if (typeIndex === 0) renderMetrics(record);
}

function valid(record) {
  const values = record.values;
  if (!values.land || (values.fertile && !isPositive(values.thickness))) return false;
  if (typeIndex === 1) return isPositive(values.mass) && Boolean(values.waste);
  if (!isPositive(values.area) || !values.soil) return false;
  return typeIndex !== 0 || (isPositive(values.depth) && record.substances.length > 0 &&
    record.substances.every(substance => substance.name &&
      substance.samples.every(sample => isPositive(sample.actual) && isPositive(sample.norm))));
}

function renderResults() {
  const grandTotal = groups.flatMap(group => group.records).reduce((sum, record) => sum + (record.result ?? 0), 0);
  byId("total").textContent = grandTotal ? money.format(grandTotal) : "—";
  const indexes = view === "all" ? types.map((_, index) => index) : [typeIndex];
  const blocks = indexes.map(index => {
    const entries = groups[index].records.filter(record => record.result !== null);
    if (!entries.length) return "";
    const total = entries.reduce((sum, entry) => sum + entry.result, 0);
    return `<details class="result-block" ${view === "current" || index === typeIndex ? "open" : ""}><summary>${types[index].title}</summary>
      <p>${money.format(total)}</p><ul>${entries.map(entry =>
        `<li><span>${escapeHtml(entry.name || "Без названия")}</span><span>${money.format(entry.result)}</span></li>`).join("")}</ul></details>`;
  }).join("");
  byId("results").innerHTML = blocks ? blocks + '<p class="badge">Демонстрационные суммы. Методика расчёта в прототипе не применяется.</p>'
    : '<p class="empty">По этой формуле нет расчетов.<br>Заполните все необходимые параметры и нажмите «Рассчитать».</p>';
}

function render() {
  byId("types").innerHTML = types.map((type, index) =>
    `<button data-type="${index}" aria-label="${type.title}" ${index === typeIndex ? 'aria-current="true"' : ""}>${type.short}</button>`).join("");
  renderEditor();
  renderResults();
}

function invalidate(record) {
  record.result = null;
  if (record.submitted && valid(record)) editor.querySelector(".error")?.remove();
  renderResults();
}

editor.addEventListener("input", event => {
  const input = event.target;
  const field = input.dataset.field;
  if (!field || input.type === "checkbox") return;
  const record = current();
  const [category, sub, sample, key] = field.split(":");
  if (category === "name") {
    record.name = input.value;
    editor.querySelector(".record-tabs .active button").textContent = input.value || "Без названия";
    renderResults();
    return;
  }
  if (category === "sample") {
    record.substances[sub].samples[sample][key] = input.value;
    renderMetrics(record);
  } else if (category === "sub") {
    record.substances[sub].name = input.value;
  } else {
    record.values[field] = input.value;
    if ((field === "density" || field === "volume") && isPositive(record.values.density) && isPositive(record.values.volume)) {
      record.values.mass = Number((record.values.density * record.values.volume).toPrecision(12));
      editor.querySelector('[data-field="mass"]').value = record.values.mass;
    }
  }
  if (input.type === "number" ? isPositive(input.value) : input.value) {
    input.classList.remove("invalid");
    input.removeAttribute("aria-invalid");
  }
  invalidate(record);
});

editor.addEventListener("change", event => {
  const input = event.target;
  if (input.type !== "checkbox") return;
  const record = current();
  record.values[input.dataset.field] = input.checked;
  invalidate(record);
  if (input.dataset.field === "fertile") {
    renderEditor();
    editor.querySelector('[data-field="fertile"]').focus();
  }
});

editor.addEventListener("click", event => {
  const button = event.target.closest("[data-action]");
  if (!button) return;
  const group = groups[typeIndex];
  const record = current();
  const [index, sampleIndex] = (button.dataset.index ?? "").split(":").map(Number);
  switch (button.dataset.action) {
    case "select-record": group.active = index; break;
    case "add-record":
      group.records.push(makeRecord(typeIndex, ++group.sequence));
      group.active = group.records.length - 1;
      break;
    case "duplicate": {
      const clone = structuredClone(record);
      Object.assign(clone, { name: record.name + " — копия", result: null, submitted: false });
      group.records.push(clone);
      group.active = group.records.length - 1;
      break;
    }
    case "remove-record":
      group.records.splice(index, 1);
      if (index < group.active) group.active--;
      group.active = Math.min(group.active, group.records.length - 1);
      break;
    case "add-substance": record.substances.push(makeSubstance()); invalidate(record); break;
    case "remove-substance": record.substances.splice(index, 1); invalidate(record); break;
    case "add-sample": record.substances[index].samples.push({ actual: "", norm: "" }); invalidate(record); break;
    case "remove-sample": record.substances[index].samples.splice(sampleIndex, 1); invalidate(record); break;
  }
  renderEditor();
  renderResults();
  const focusTargets = {
    "select-record": ".record-tabs .active button",
    "add-record": '[data-field="name"]',
    "duplicate": '[data-field="name"]',
    "remove-record": ".record-tabs .active button",
    "add-substance": ".substance:last-child select",
    "remove-substance": '[data-action="add-substance"]',
    "add-sample": `[data-field="sample:${index}:${record.substances[index]?.samples.length - 1}:actual"]`,
    "remove-sample": ".samples .add-sample",
  };
  editor.querySelector(focusTargets[button.dataset.action])?.focus();
});

byId("types").addEventListener("click", event => {
  const button = event.target.closest("[data-type]");
  if (!button) return;
  typeIndex = Number(button.dataset.type);
  render();
  byId("types").querySelector("[aria-current]").focus();
});

byId("result-tabs").addEventListener("click", event => {
  const button = event.target.closest("[data-view]");
  if (!button) return;
  view = button.dataset.view;
  byId("result-tabs").querySelectorAll("button").forEach(item => item.setAttribute("aria-pressed", String(item === button)));
  renderResults();
});

byId("calculate").addEventListener("click", () => {
  const record = current();
  record.submitted = true;
  record.result = valid(record) ? types[typeIndex].amount : null;
  renderEditor();
  renderResults();
  if (!valid(record)) (editor.querySelector(".invalid") || editor.querySelector('[data-action="add-substance"]'))?.focus();
});

byId("year").addEventListener("input", event => {
  byId("deflator").textContent = event.target.value === "2025" ? "2,35" : "—";
  groups.flatMap(group => group.records).forEach(record => { record.result = null; });
  renderResults();
});

byId("clear").addEventListener("click", () => {
  confirm.returnValue = "cancel";
  confirm.showModal();
});
confirm.addEventListener("close", () => {
  if (confirm.returnValue !== "clear") return;
  groups = makeGroups();
  byId("year").value = "2025";
  byId("deflator").textContent = "2,35";
  render();
});

byId("brand").insertAdjacentHTML("afterbegin", icon("TypeSimple"));
document.querySelector(".account").insertAdjacentHTML("beforeend", icon("ArrowDown"));
byId("rail").innerHTML = [
  ["SolidCommentSolid","Новости"], ["SolidOrganisationSolid","Объекты"], ["SolidCatalogSolid","Реестр"],
  ["SolidCalculateSolid","Расчеты"], ["SolidSearchSolid","Поиск"], ["SolidTesterAtSolid","Словарь"],
  ["SolidSupportSolid","Поддержка"], ["SolidHelpSolid","О системе"],
].map(([asset, label], index) => `<span title="${label}" ${index === 3 ? 'aria-current="page"' : ""} ${index === 6 ? 'class="bottom"' : ""}>${icon(asset)}</span>`).join("");
render();
