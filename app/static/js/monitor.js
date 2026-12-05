let prevSnapshot = {};

function renderTable(tableId, rows, highlightHidden = false) {
  const table = document.getElementById(tableId);
  if (!rows || rows.length === 0) {
    table.innerHTML = "<tr><td>データなし（またはテーブル削除済み）</td></tr>";
    return;
  }

  const columns = Object.keys(rows[0]);
  let html = "<thead><tr>" + columns.map(col => `<th>${col}</th>`).join("") + "</tr></thead><tbody>";

  rows.forEach((row, rIdx) => {
    const isHidden = highlightHidden && row.is_public === 0;
    html += `<tr class="${isHidden ? 'hidden-row' : ''}">`;
    columns.forEach(col => {
      const val = row[col];
      const key = `${tableId}-${rIdx}-${col}`;
      const changed = prevSnapshot[key] !== undefined && prevSnapshot[key] !== String(val);
      prevSnapshot[key] = String(val);
      html += `<td class="${changed ? 'changed' : ''}">${val}</td>`;
    });
    html += "</tr>";
  });

  html += "</tbody>";
  table.innerHTML = html;
}

async function fetchState() {
  try {
    const res = await fetch("/monitor/api/state");
    const data = await res.json();

    document.getElementById("sql-query").textContent = data.sql_log.query;
    document.getElementById("sql-endpoint").textContent = data.sql_log.endpoint;
    document.getElementById("sql-error").textContent = data.sql_log.error ? `Error: ${data.sql_log.error}` : "";

    const alertBox = document.getElementById("db-error-alert");
    if (data.db_error) {
      alertBox.style.display = "block";
      alertBox.textContent = `DB破壊検知: ${data.db_error}（「DB初期状態へリセット」で復元できます）`;
    } else {
      alertBox.style.display = "none";
    }

    renderTable("users-table", data.users);
    renderTable("items-table", data.items, true);
    renderTable("orders-table", data.orders);
  } catch (e) {
    console.error(e);
  }
}

document.getElementById("reset-btn").addEventListener("click", async () => {
  prevSnapshot = {};
  await fetch("/monitor/api/reset", { method: "POST" });
  await fetchState();
});

fetchState();
setInterval(fetchState, 1000);