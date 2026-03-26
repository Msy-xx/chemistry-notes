// 简化版 Bridge - 直接用 Node 运行，不依赖 Trae 插件架构
const http = require('http');
const { exec } = require('child_process');
const fs = require('fs');
const path = require('path');

const PORT = 54321;

// 模拟 VS Code API
const mockVSCode = {
    window: {
        activeTextEditor: null,
        showInformationMessage: (msg) => console.log('[INFO]', msg),
        showErrorMessage: (msg) => console.error('[ERROR]', msg),
        createOutputChannel: (name) => ({
            appendLine: (msg) => console.log(`[${name}]`, msg)
        })
    },
    workspace: {
        workspaceFolders: null,
        openTextDocument: (uri) => Promise.resolve({
            getText: () => fs.readFileSync(uri.fsPath, 'utf8'),
            save: () => Promise.resolve()
        }),
        findFiles: () => Promise.resolve([]),
        fs: {
            writeFile: (uri, content) => {
                fs.writeFileSync(uri.fsPath, content);
                return Promise.resolve();
            }
        }
    },
    Uri: {
        file: (path) => ({ fsPath: path })
    },
    Range: class Range {
        constructor(start, end) { this.start = start; this.end = end; }
    },
    Position: class Position {
        constructor(line, char) { this.line = line; this.character = char; }
    },
    Selection: class Selection {
        constructor(anchor, active) {
            this.anchor = anchor;
            this.active = active;
            this.start = anchor;
            this.end = active;
        }
    },
    languages: {
        getDiagnostics: () => new Map()
    }
};

// 简单的文件追踪（模拟编辑器状态）
let currentFile = null;
let currentContent = '';
let cursorPosition = { line: 0, character: 0 };

const server = http.createServer(async (req, res) => {
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Content-Type', 'application/json');
    
    const url = req.url;
    
    try {
        let result;
        
        switch (url) {
            case '/health':
                result = { status: 'ok', timestamp: new Date().toISOString() };
                break;
                
            case '/context':
                result = {
                    file: currentFile ? {
                        path: currentFile,
                        language: path.extname(currentFile).slice(1) || 'txt',
                        lineCount: currentContent.split('\n').length
                    } : null,
                    content: currentContent,
                    cursor: cursorPosition,
                    selection: { text: '' }
                };
                break;
                
            case '/set-context':
                const body = await readBody(req);
                if (body.file) currentFile = body.file;
                if (body.content !== undefined) currentContent = body.content;
                if (body.cursor) cursorPosition = body.cursor;
                result = { success: true, file: currentFile };
                break;
                
            case '/write':
                const writeBody = await readBody(req);
                if (writeBody.path && writeBody.content) {
                    fs.writeFileSync(writeBody.path, writeBody.content, 'utf8');
                    currentFile = writeBody.path;
                    currentContent = writeBody.content;
                    result = { success: true, path: writeBody.path };
                } else {
                    result = { error: 'Missing path or content' };
                }
                break;
                
            case '/insert':
                const insertBody = await readBody(req);
                if (insertBody.content) {
                    const lines = currentContent.split('\n');
                    const line = cursorPosition.line;
                    const char = cursorPosition.character;
                    
                    if (lines[line]) {
                        lines[line] = lines[line].slice(0, char) + insertBody.content + lines[line].slice(char);
                        currentContent = lines.join('\n');
                        result = { success: true, inserted: insertBody.content.length };
                    } else {
                        result = { error: 'Invalid cursor position' };
                    }
                } else {
                    result = { error: 'Missing content' };
                }
                break;
                
            case '/execute':
                const execBody = await readBody(req);
                if (execBody.command) {
                    result = await new Promise((resolve) => {
                        exec(execBody.command, { cwd: execBody.cwd }, (error, stdout, stderr) => {
                            resolve({
                                success: !error,
                                stdout: stdout.toString(),
                                stderr: stderr.toString(),
                                error: error ? error.message : null
                            });
                        });
                    });
                } else {
                    result = { error: 'Missing command' };
                }
                break;
                
            case '/diagnostics':
                result = { files: [], total: 0 };
                break;
                
            default:
                result = { 
                    error: 'Unknown endpoint',
                    available: ['/health', '/context', '/set-context', '/write', '/insert', '/execute', '/diagnostics']
                };
        }
        
        res.writeHead(200);
        res.end(JSON.stringify(result, null, 2));
        
    } catch (err) {
        res.writeHead(500);
        res.end(JSON.stringify({ error: err.message }));
    }
});

function readBody(req) {
    return new Promise((resolve) => {
        let body = '';
        req.on('data', chunk => body += chunk);
        req.on('end', () => {
            try {
                resolve(JSON.parse(body || '{}'));
            } catch {
                resolve({});
            }
        });
    });
}

server.listen(PORT, () => {
    console.log('='.repeat(50));
    console.log('OpenClaw Bridge (Standalone Mode)');
    console.log('Running on http://localhost:' + PORT);
    console.log('='.repeat(50));
    console.log('\nAvailable endpoints:');
    console.log('  GET  /health        - Check status');
    console.log('  GET  /context       - Get current file/context');
    console.log('  POST /set-context   - Set current file/content');
    console.log('  POST /write         - Write to file');
    console.log('  POST /insert        - Insert at cursor');
    console.log('  POST /execute       - Run command');
    console.log('  GET  /diagnostics   - Get errors (mock)');
    console.log('\nPress Ctrl+C to stop');
    console.log('='.repeat(50));
});

server.on('error', (err) => {
    if (err.code === 'EADDRINUSE') {
        console.error('ERROR: Port', PORT, 'is already in use!');
        console.log('Try: taskkill /f /im node.exe');
    } else {
        console.error('Server error:', err.message);
    }
    process.exit(1);
});