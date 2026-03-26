#!/usr/bin/env node
/**
 * Trae Bridge Client - 调用本地 Bridge 服务
 */

const http = require('http');

const PORT = 54321;
const HOST = 'localhost';

function makeRequest(path, method = 'GET', data = null) {
    return new Promise((resolve, reject) => {
        const options = {
            hostname: HOST,
            port: PORT,
            path: path,
            method: method,
            headers: { 'Content-Type': 'application/json' }
        };

        const req = http.request(options, (res) => {
            let body = '';
            res.on('data', chunk => body += chunk);
            res.on('end', () => {
                try {
                    resolve(JSON.parse(body));
                } catch {
                    resolve(body);
                }
            });
        });

        req.on('error', reject);
        if (data) req.write(JSON.stringify(data));
        req.end();
    });
}

async function main() {
    const args = process.argv.slice(2);
    const cmd = args[0];

    switch (cmd) {
        case 'read':
        case 'context': {
            const result = await makeRequest('/context');
            console.log('📄 File:', result.file?.path || 'None');
            console.log('📝 Content:');
            console.log(result.content || '(empty)');
            break;
        }
        
        case 'status':
        case 'health': {
            const result = await makeRequest('/health');
            console.log('✅ Bridge:', result.status);
            console.log('🕐', result.timestamp);
            break;
        }
        
        case 'write': {
            const filePath = args[1];
            const content = args.slice(2).join(' ');
            if (!filePath || !content) {
                console.log('Usage: trae-client write <file-path> <content>');
                return;
            }
            const result = await makeRequest('/write', 'POST', { 
                path: filePath, 
                content: content 
            });
            console.log(result.success ? '✅ Written' : '❌ Error:', result.error);
            break;
        }
        
        case 'insert': {
            const content = args.slice(1).join(' ');
            const result = await makeRequest('/insert', 'POST', { content });
            console.log(result.success ? '✅ Inserted' : '❌ Error:', result.error);
            break;
        }
        
        case 'run': {
            const command = args.slice(1).join(' ');
            console.log('🚀 Running:', command);
            const result = await makeRequest('/execute', 'POST', { command });
            console.log(result.success ? '✅ Done' : '❌ Error:', result.error);
            if (result.stdout) console.log('\n📤 stdout:\n', result.stdout);
            if (result.stderr) console.log('\n📥 stderr:\n', result.stderr);
            break;
        }
        
        default:
            console.log('Trae Bridge Client\n');
            console.log('Usage:');
            console.log('  trae-client status          # Check bridge status');
            console.log('  trae-client read            # Read current file');
            console.log('  trae-client write <path> <content>');
            console.log('  trae-client insert <content>');
            console.log('  trae-client run <command>');
    }
}

main().catch(err => {
    console.error('❌ Error:', err.message);
    console.log('\n💡 Make sure Bridge is running:');
    console.log('   node bridge-standalone.js');
});