/**
 * HealthGuard AI – Frontend Chat Logic
 */

const messagesEl  = document.getElementById('messages');
const homeScreen  = document.getElementById('homeScreen');
const inputEl     = document.getElementById('messageInput');
const sendBtn     = document.getElementById('sendBtn');
const typingEl    = document.getElementById('typingIndicator');
const clearBtn    = document.getElementById('clearBtn');
const charCountEl = document.getElementById('charCount');

let hasStartedChat = false;

// ── HELPERS ──────────────────────────────────────────────────

function getTime() {
    return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function scrollBottom() {
    messagesEl.scrollTop = messagesEl.scrollHeight;
}

function showChat() {
    if (!hasStartedChat) {
        homeScreen.style.display = 'none';
        messagesEl.style.display = 'flex';
        hasStartedChat = true;
    }
}

function renderMarkdown(text) {
    return text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/(?<!\*)\*(?!\*)([^*]+)\*(?!\*)/g, '<em>$1</em>')
        .replace(/^### (.+)$/gm, '<h3>$1</h3>')
        .replace(/^## (.+)$/gm, '<h2>$1</h2>')
        .replace(/^# (.+)$/gm, '<h2>$1</h2>')
        .replace(/```[\w]*\n([\s\S]*?)```/g, '<pre><code>$1</code></pre>')
        .replace(/`([^`]+)`/g, '<code>$1</code>')
        .replace(/^[•\-\*] (.+)$/gm, '<li>$1</li>')
        .replace(/^\d+\. (.+)$/gm, '<li>$1</li>')
        .replace(/(<li>.*<\/li>\n?)+/g, match => `<ul>${match}</ul>`)
        .replace(/\n\n/g, '</p><p>')
        .replace(/\n/g, '<br>');
}

function escapeHTML(str) {
    return str
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/\n/g, '<br>');
}

// ── RENDER MESSAGES ──────────────────────────────────────────

function appendMessage(role, text, meta = {}) {
    const div = document.createElement('div');
    div.className = `message ${role}`;

    const avatarHTML = role === 'assistant'
        ? `<div class="msg-avatar">
               <svg viewBox="0 0 24 24" fill="none" width="18" height="18">
                   <rect width="24" height="24" rx="6" fill="#0D7D55"/>
                   <path d="M12 5v14M5 12h14" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
               </svg>
           </div>`
        : `<div class="msg-avatar"><span class="user-avatar-icon">👤</span></div>`;

    const nameHTML = role === 'assistant' ? 'HealthGuard AI' : 'You';
    const time = meta.timestamp || getTime();

    const kbBadge = (role === 'assistant' && meta.has_kb_data)
        ? `<div class="kb-badge">📚 Clinical KB referenced</div>`
        : '';

    const bodyContent = role === 'assistant'
        ? `<p>${renderMarkdown(text)}</p>${kbBadge}`
        : `<p>${escapeHTML(text)}</p>`;

    div.innerHTML = `
        ${avatarHTML}
        <div class="msg-content">
            <div class="msg-header">
                <span class="msg-name">${nameHTML}</span>
                <span class="msg-time">${time}</span>
            </div>
            <div class="msg-body">${bodyContent}</div>
        </div>`;

    messagesEl.appendChild(div);
    scrollBottom();
}

// ── SEND MESSAGE ─────────────────────────────────────────────

async function sendMessage() {
    const text = inputEl.value.trim();
    if (!text) return;

    showChat();
    appendMessage('user', text);
    inputEl.value = '';
    inputEl.style.height = 'auto';
    charCountEl.textContent = '0 / 2000';
    sendBtn.disabled = true;

    typingEl.style.display = 'flex';
    scrollBottom();

    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        });

        const data = await res.json();
        typingEl.style.display = 'none';

        if (data.error) {
            appendMessage('assistant', `⚠️ Error: ${data.error}`);
        } else {
            appendMessage('assistant', data.response, {
                timestamp: data.timestamp,
                has_kb_data: data.has_kb_data
            });
        }
    } catch (err) {
        typingEl.style.display = 'none';
        appendMessage('assistant', '⚠️ Network error. Please check your connection and try again.');
    }
}

// ── CLEAR SESSION ────────────────────────────────────────────

clearBtn.addEventListener('click', async () => {
    if (!confirm('Clear this session and return to the home screen?')) return;
    try { await fetch('/api/reset', { method: 'POST' }); } catch (_) {}
    messagesEl.innerHTML = '';
    messagesEl.style.display = 'none';
    homeScreen.style.display = 'flex';
    hasStartedChat = false;
});

// ── INPUT HANDLERS ───────────────────────────────────────────

inputEl.addEventListener('input', () => {
    inputEl.style.height = 'auto';
    inputEl.style.height = Math.min(inputEl.scrollHeight, 160) + 'px';
    const len = inputEl.value.length;
    charCountEl.textContent = `${len} / 2000`;
    charCountEl.style.color = len > 1800 ? '#FC8181' : '';
    sendBtn.disabled = inputEl.value.trim().length === 0;
});

inputEl.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        if (!sendBtn.disabled) sendMessage();
    }
});

sendBtn.addEventListener('click', () => {
    if (!sendBtn.disabled) sendMessage();
});

// ── QUICK ACTION BUTTONS — click loads AND sends immediately ─

document.querySelectorAll('.quick-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const prompt = btn.getAttribute('data-prompt');
        inputEl.value = prompt;
        inputEl.dispatchEvent(new Event('input'));
        sendMessage();
    });
});