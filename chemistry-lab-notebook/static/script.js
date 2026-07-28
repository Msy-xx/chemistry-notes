let allRecords = [];
let currentRecordId = null;
let editingRecordId = null;

document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('date').value = new Date().toISOString().split('T')[0];
    loadRecords();

    document.getElementById('searchInput').addEventListener('input', (e) => {
        searchRecords(e.target.value);
    });

    document.getElementById('experimentForm').addEventListener('submit', (e) => {
        e.preventDefault();
        saveRecord();
    });
});

async function loadRecords() {
    const res = await fetch('/api/records');
    allRecords = await res.json();
    displayRecordList(allRecords);
    updateStats(allRecords);
    updateProjectFilter(allRecords);
}

function displayRecordList(records) {
    const list = document.getElementById('recordList');
    if (records.length === 0) {
        list.innerHTML = '<div class="empty-state">暂无实验记录，点击右上角新建</div>';
        return;
    }

    list.innerHTML = records.map(r => `
        <div class="record-card" onclick="showRecordDetail('${r.id}')">
            <div class="record-header">
                <h3 class="record-title">${escapeHtml(r.title)}</h3>
                <span class="record-date">${r.date}</span>
            </div>
            <div class="record-meta">
                ${r.project ? `<span class="project-tag">${escapeHtml(r.project)}</span>` : ''}
                <span class="file-count">${r.images.length} 图 ${r.pdfs.length} PDF</span>
            </div>
            <div class="record-preview">
                ${r.purpose ? `<div class="preview-line">${escapeHtml(r.purpose.substring(0, 100))}</div>` : ''}
            </div>
        </div>
    `).join('');
}

function updateStats(records) {
    document.getElementById('totalCount').textContent = records.length;
}

function updateProjectFilter(records) {
    const projects = [...new Set(records.map(r => r.project).filter(Boolean))];
    const filter = document.getElementById('projectFilter');
    if (projects.length === 0) {
        filter.innerHTML = '<div class="no-projects">暂无项目</div>';
        return;
    }
    filter.innerHTML = projects.map(p => `
        <div class="project-item" onclick="filterByProject('${escapeHtml(p)}')">${escapeHtml(p)}</div>
    `).join('');
}

function filterByProject(project) {
    const filtered = allRecords.filter(r => r.project === project);
    displayRecordList(filtered);
}

function showCreateForm() {
    editingRecordId = null;
    document.getElementById('formTitle').textContent = '新建实验记录';
    document.getElementById('experimentForm').reset();
    document.getElementById('date').value = new Date().toISOString().split('T')[0];
    loadReagentTable([]);
    loadStepTable([]);
    document.getElementById('recordList').classList.add('hidden');
    document.getElementById('recordDetail').classList.add('hidden');
    document.getElementById('recordForm').classList.remove('hidden');
}

function showEditForm(id) {
    editingRecordId = id;
    const record = allRecords.find(r => r.id === id);
    if (!record) return;

    document.getElementById('formTitle').textContent = '编辑实验记录';
    document.getElementById('title').value = record.title || '';
    document.getElementById('purpose').value = record.purpose || '';
    document.getElementById('project').value = record.project || '';
    document.getElementById('date').value = record.date || '';
    loadReagentTable(record.reagents || []);
    loadStepTable(record.steps || []);
    document.getElementById('results').value = record.results || '';
    document.getElementById('notes').value = record.notes || '';

    document.getElementById('recordList').classList.add('hidden');
    document.getElementById('recordDetail').classList.add('hidden');
    document.getElementById('recordForm').classList.remove('hidden');
}

function hideForm() {
    document.getElementById('recordForm').classList.add('hidden');
    document.getElementById('recordList').classList.remove('hidden');
    editingRecordId = null;
}

async function saveRecord() {
    const reagents = collectReagentTable();
    const steps = collectStepTable();
    const data = {
        title: document.getElementById('title').value,
        purpose: document.getElementById('purpose').value,
        project: document.getElementById('project').value,
        date: document.getElementById('date').value,
        reagents: reagents,
        steps: steps,
        results: document.getElementById('results').value,
        notes: document.getElementById('notes').value
    };

    if (editingRecordId) {
        await fetch(`/api/records/${editingRecordId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
    } else {
        const res = await fetch('/api/records', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const newRecord = await res.json();
        currentRecordId = newRecord.id;
    }

    await loadRecords();
    hideForm();
    if (currentRecordId) showRecordDetail(currentRecordId);
}

function showRecordDetail(id) {
    currentRecordId = id;
    const record = allRecords.find(r => r.id === id);
    if (!record) return;

    const detail = document.getElementById('recordDetail');
    detail.innerHTML = `
        <div class="detail-header">
            <div class="detail-title-section">
                <h2>${escapeHtml(record.title)}</h2>
                <div class="detail-meta">
                    <span class="detail-date">${record.date}</span>
                    ${record.project ? `<span class="detail-project">${escapeHtml(record.project)}</span>` : ''}
                </div>
                ${record.purpose ? `<div class="detail-purpose">实验目的：${escapeHtml(record.purpose)}</div>` : ''}
            </div>
            <div class="detail-actions">
                <button onclick="showEditForm('${record.id}')" class="btn-secondary">编辑</button>
                <button onclick="deleteRecord('${record.id}')" class="btn-danger">删除</button>
                <button onclick="closeDetail()" class="btn-secondary">返回列表</button>
            </div>
        </div>

        <div class="detail-content">
            ${record.purpose ? `
            <div class="detail-section">
                <h3>实验目的</h3>
                <div class="detail-text">${escapeHtml(record.purpose)}</div>
            </div>
            ` : ''}
            <div class="detail-section">
                <h3>反应条件</h3>
                <div class="detail-reagent-table">${renderReagentTable(record.reagents)}</div>
            </div>
            <div class="detail-section">
                <h3>实验步骤与现象</h3>
                <div class="detail-step-table">${renderStepTable(record.steps)}</div>
            </div>
            <div class="detail-section">
                <h3>结果与分析</h3>
                <div class="detail-text">${formatText(record.results)}</div>
            </div>
            <div class="detail-section">
                <h3>备注</h3>
                <div class="detail-text">${formatText(record.notes)}</div>
            </div>
        </div>

        <div class="upload-section">
            <h3>附件</h3>
            <div class="upload-zone" id="uploadZone"
                 ondrop="handleDrop(event, '${record.id}')"
                 ondragover="handleDragOver(event)"
                 ondragleave="handleDragLeave(event)">
                <div class="upload-hint">
                    <p>拖拽图片或PDF文件到此处</p>
                    <p class="upload-sub">支持 JPG PNG GIF 和 PDF 格式</p>
                </div>
                <input type="file" id="fileInput" style="display:none"
                       accept=".jpg,.jpeg,.png,.gif,.pdf"
                       onchange="handleFileSelect(event, '${record.id}')">
                <button onclick="document.getElementById('fileInput').click()" class="btn-secondary">选择文件</button>
            </div>
            <div class="upload-desc">
                <label>图谱/报告描述（可选）：</label>
                <input type="text" id="fileDescInput" placeholder="例如：样品批号20240601的HPLC分析">
            </div>
        </div>

        <div class="attachments">
            ${record.images.length > 0 ? `
                <div class="attachment-group">
                    <h4>实验图片</h4>
                    <div class="image-grid">
                        ${record.images.map(img => `
                            <div class="image-item">
                                <img src="/uploads/${img.filename}" alt="${escapeHtml(img.original_name)}"
                                     onclick="window.open('/uploads/${img.filename}', '_blank')">
                                <div class="image-name">${escapeHtml(img.original_name)}</div>
                                ${img.description ? `<div class="file-desc">${escapeHtml(img.description)}</div>` : ''}
                                <button onclick="deleteFile('${record.id}', '${img.filename}')" class="file-delete">×</button>
                            </div>
                        `).join('')}
                    </div>
                </div>
            ` : ''}
            ${record.pdfs.length > 0 ? `
                <div class="attachment-group">
                    <h4>HPLC / 分析图谱</h4>
                    <div class="pdf-list">
                        ${record.pdfs.map(pdf => `
                            <div class="pdf-item">
                                <div class="pdf-icon">PDF</div>
                                <div class="pdf-info">
                                    <div class="pdf-name">${escapeHtml(pdf.original_name)}</div>
                                    ${pdf.description ? `<div class="file-desc">${escapeHtml(pdf.description)}</div>` : ''}
                                    <a href="/uploads/${pdf.filename}" target="_blank" class="pdf-view">查看</a>
                                    <button onclick="deleteFile('${record.id}', '${pdf.filename}')" class="file-delete">×</button>
                                </div>
                            </div>
                        `).join('')}
                    </div>
                </div>
            ` : ''}
        </div>
    `;

    document.getElementById('recordList').classList.add('hidden');
    document.getElementById('recordForm').classList.add('hidden');
    document.getElementById('recordDetail').classList.remove('hidden');
}

function closeDetail() {
    document.getElementById('recordDetail').classList.add('hidden');
    document.getElementById('recordList').classList.remove('hidden');
    currentRecordId = null;
}

async function deleteRecord(id) {
    if (!confirm('确定删除这条实验记录？此操作不可恢复。')) return;
    await fetch(`/api/records/${id}`, { method: 'DELETE' });
    await loadRecords();
    closeDetail();
}

function handleDragOver(e) {
    e.preventDefault();
    e.currentTarget.classList.add('dragover');
}

function handleDragLeave(e) {
    e.currentTarget.classList.remove('dragover');
}

function handleDrop(e, recordId) {
    e.preventDefault();
    e.currentTarget.classList.remove('dragover');
    const files = e.dataTransfer.files;
    uploadFiles(recordId, files);
}

function handleFileSelect(e, recordId) {
    const files = e.target.files;
    uploadFiles(recordId, files);
}

async function uploadFiles(recordId, files) {
    const desc = document.getElementById('fileDescInput')?.value?.trim() || '';
    for (const file of files) {
        const formData = new FormData();
        formData.append('file', file);
        if (desc) {
            formData.append('description', desc);
        }
        await fetch(`/api/records/${recordId}/upload`, {
            method: 'POST',
            body: formData
        });
    }
    document.getElementById('fileDescInput').value = '';
    await loadRecords();
    showRecordDetail(recordId);
}

async function deleteFile(recordId, filename) {
    if (!confirm('确定删除此文件？')) return;
    await fetch(`/api/records/${recordId}/delete_file`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ filename })
    });
    await loadRecords();
    showRecordDetail(recordId);
}

async function searchRecords(query) {
    if (!query) {
        displayRecordList(allRecords);
        return;
    }
    const res = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
    const filtered = await res.json();
    displayRecordList(filtered);
}

function formatText(text) {
    if (!text) return '<em class="empty">无内容</em>';
    return escapeHtml(text).replace(/\n/g, '<br>');
}

function escapeHtml(str) {
    if (!str) return '';
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
}

// ===== Reagent Table Functions =====

function addReagentRow() {
    const tbody = document.getElementById('reagentTableBody');
    const row = document.createElement('tr');
    row.className = 'reagent-row';
    row.innerHTML = `
        <td><input type="text" class="reagent-name" placeholder="名称"></td>
        <td><input type="text" class="reagent-use" placeholder="底物/试剂/溶剂"></td>
        <td><input type="text" class="reagent-cas" placeholder="CAS号"></td>
        <td><input type="text" class="reagent-batch" placeholder="批号"></td>
        <td><input type="text" class="reagent-mw" placeholder="g/mol"></td>
        <td><input type="text" class="reagent-eq" placeholder="eq"></td>
        <td><input type="text" class="reagent-amount" placeholder="mg/mL"></td>
        <td><input type="text" class="reagent-source" placeholder="来源"></td>
        <td><input type="text" class="reagent-note" placeholder="备注"></td>
        <td><button type="button" class="btn-del-row" onclick="deleteReagentRow(this)">×</button></td>
    `;
    tbody.appendChild(row);
}

function deleteReagentRow(btn) {
    const row = btn.closest('tr');
    row.remove();
}

function collectReagentTable() {
    const rows = document.querySelectorAll('#reagentTableBody .reagent-row');
    const reagents = [];
    rows.forEach(row => {
        const name = row.querySelector('.reagent-name').value.trim();
        if (!name) return;
        reagents.push({
            name: name,
            use: row.querySelector('.reagent-use').value.trim(),
            cas: row.querySelector('.reagent-cas').value.trim(),
            batch: row.querySelector('.reagent-batch').value.trim(),
            mw: row.querySelector('.reagent-mw').value.trim(),
            eq: row.querySelector('.reagent-eq').value.trim(),
            amount: row.querySelector('.reagent-amount').value.trim(),
            source: row.querySelector('.reagent-source').value.trim(),
            note: row.querySelector('.reagent-note').value.trim()
        });
    });
    return reagents;
}

function loadReagentTable(reagents) {
    const tbody = document.getElementById('reagentTableBody');
    tbody.innerHTML = '';
    if (reagents.length === 0) {
        addReagentRow();
        return;
    }
    reagents.forEach(r => {
        const row = document.createElement('tr');
        row.className = 'reagent-row';
        row.innerHTML = `
            <td><input type="text" class="reagent-name" value="${escapeHtml(r.name || '')}" placeholder="名称"></td>
            <td><input type="text" class="reagent-use" value="${escapeHtml(r.use || '')}" placeholder="底物/试剂/溶剂"></td>
            <td><input type="text" class="reagent-cas" value="${escapeHtml(r.cas || '')}" placeholder="CAS号"></td>
            <td><input type="text" class="reagent-batch" value="${escapeHtml(r.batch || '')}" placeholder="批号"></td>
            <td><input type="text" class="reagent-mw" value="${escapeHtml(r.mw || '')}" placeholder="g/mol"></td>
            <td><input type="text" class="reagent-eq" value="${escapeHtml(r.eq || '')}" placeholder="eq"></td>
            <td><input type="text" class="reagent-amount" value="${escapeHtml(r.amount || '')}" placeholder="mg/mL"></td>
            <td><input type="text" class="reagent-source" value="${escapeHtml(r.source || '')}" placeholder="来源"></td>
            <td><input type="text" class="reagent-note" value="${escapeHtml(r.note || '')}" placeholder="备注"></td>
            <td><button type="button" class="btn-del-row" onclick="deleteReagentRow(this)">×</button></td>
        `;
        tbody.appendChild(row);
    });
}

function renderReagentTable(reagents) {
    if (!reagents || reagents.length === 0) {
        return '<p class="empty">暂无试剂数据</p>';
    }
    return `
        <table class="reagent-table-view">
            <thead>
                <tr>
                    <th>名称</th>
                    <th>用途</th>
                    <th>CAS号</th>
                    <th>批号</th>
                    <th>分子量</th>
                    <th>当量</th>
                    <th>投料量</th>
                    <th>来源</th>
                    <th>备注</th>
                </tr>
            </thead>
            <tbody>
                ${reagents.map(r => `
                    <tr>
                        <td>${escapeHtml(r.name || '')}</td>
                        <td>${escapeHtml(r.use || '')}</td>
                        <td>${escapeHtml(r.cas || '')}</td>
                        <td>${escapeHtml(r.batch || '')}</td>
                        <td>${escapeHtml(r.mw || '')}</td>
                        <td>${escapeHtml(r.eq || '')}</td>
                        <td>${escapeHtml(r.amount || '')}</td>
                        <td>${escapeHtml(r.source || '')}</td>
                        <td>${escapeHtml(r.note || '')}</td>
                    </tr>
                `).join('')}
            </tbody>
        </table>
    `;
}

// ===== Step Table Functions =====

function addStepRow() {
    const tbody = document.getElementById('stepTableBody');
    const row = document.createElement('tr');
    row.className = 'step-row';
    row.innerHTML = `
        <td><input type="text" class="step-num" placeholder="1"></td>
        <td><input type="text" class="step-action" placeholder="操作"></td>
        <td><input type="text" class="step-observation" placeholder="观察到的现象"></td>
        <td><button type="button" class="btn-del-row" onclick="deleteStepRow(this)">×</button></td>
    `;
    tbody.appendChild(row);
}

function deleteStepRow(btn) {
    const row = btn.closest('tr');
    row.remove();
}

function collectStepTable() {
    const rows = document.querySelectorAll('#stepTableBody .step-row');
    const steps = [];
    rows.forEach(row => {
        const num = row.querySelector('.step-num').value.trim();
        const action = row.querySelector('.step-action').value.trim();
        if (!num && !action) return;
        steps.push({
            num: num,
            action: action,
            observation: row.querySelector('.step-observation').value.trim()
        });
    });
    return steps;
}

function loadStepTable(steps) {
    const tbody = document.getElementById('stepTableBody');
    tbody.innerHTML = '';
    if (steps.length === 0) {
        addStepRow();
        return;
    }
    steps.forEach(s => {
        const row = document.createElement('tr');
        row.className = 'step-row';
        row.innerHTML = `
            <td><input type="text" class="step-num" value="${escapeHtml(s.num || '')}" placeholder="1"></td>
            <td><input type="text" class="step-action" value="${escapeHtml(s.action || '')}" placeholder="操作"></td>
            <td><input type="text" class="step-observation" value="${escapeHtml(s.observation || '')}" placeholder="观察到的现象"></td>
            <td><button type="button" class="btn-del-row" onclick="deleteStepRow(this)">×</button></td>
        `;
        tbody.appendChild(row);
    });
}

function renderStepTable(steps) {
    if (!steps || steps.length === 0) {
        return '<p class="empty">暂无步骤数据</p>';
    }
    return `
        <table class="step-table-view">
            <thead>
                <tr>
                    <th>步骤</th>
                    <th>操作内容</th>
                    <th>观察现象</th>
                </tr>
            </thead>
            <tbody>
                ${steps.map(s => `
                    <tr>
                        <td>${escapeHtml(s.num || '')}</td>
                        <td>${escapeHtml(s.action || '')}</td>
                        <td>${escapeHtml(s.observation || '')}</td>
                    </tr>
                `).join('')}
            </tbody>
        </table>
    `;
}
