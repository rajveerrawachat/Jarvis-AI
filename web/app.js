const navItems = [
  ['⌂', 'Home'], ['◉', 'Voice'], ['▤', 'Memory'], ['◌', 'Vision'], ['⌘', 'Automations'], ['⚙', 'System'],
];
const quickActions = [
  ['◌', 'Ask', 'What should we focus on today?'],
  ['✦', 'Plan', 'Create a focused plan for my next task'],
  ['≡', 'Summarize', 'Summarize the latest activity'],
  ['◫', 'Analyze', 'Analyze current system performance'],
  ['&lt;/&gt;', 'Create', 'Help me create something new'],
  ['⚙', 'Automate', 'Show available automations'],
];
const telemetry = [
  { name: 'CPU', value: 28, reading: '3.4 GHz', note: 'Stable performance' },
  { name: 'MEMORY', value: 46, reading: '7.4 / 16 GB', note: 'Optimal allocation' },
  { name: 'NETWORK', value: 12, reading: '48 Mbps', note: 'Secure connection' },
];

const nav = document.querySelector('#primary-nav');
const quickActionHost = document.querySelector('#quick-actions');
const telemetryHost = document.querySelector('#telemetry-cards');
const form = document.querySelector('#command-form');
const input = document.querySelector('#command-input');
const title = document.querySelector('#deck-title');
const activityLog = document.querySelector('#activity-log');
const modeLabel = document.querySelector('#mode-label');

nav.innerHTML = navItems.map(([icon, label], index) => `
  <button class="nav-button ${index === 0 ? 'is-active' : ''}" data-module="${label}">
    <span aria-hidden="true">${icon}</span>${label}
  </button>`).join('');

quickActionHost.innerHTML = quickActions.map(([icon, label, prompt]) => `
  <button class="action-button" data-prompt="${prompt}"><span>${icon}</span>${label}</button>`).join('');

telemetryHost.innerHTML = telemetry.map(({ name, value, reading, note }) => `
  <section class="telemetry-card">
    <div class="telemetry-heading"><h2>${name}</h2><span>${reading}</span></div>
    <div class="gauge-row">
      <div class="gauge" style="--value:${value}"><b>${value}%</b></div>
      <div class="signal" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
    </div>
    <p>${note}</p>
  </section>`).join('');

function setClock() {
  const now = new Date();
  document.querySelector('#clock').textContent = now.toLocaleString([], {
    weekday: 'short', month: 'short', day: '2-digit', hour: '2-digit', minute: '2-digit',
  }).toUpperCase();
}

function addActivity(message) {
  const item = document.createElement('p');
  item.innerHTML = `<time>${new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}</time>${message}`;
  activityLog.prepend(item);
  while (activityLog.children.length > 2) activityLog.lastElementChild.remove();
}

function executeCommand(command) {
  const cleanCommand = command.trim();
  if (!cleanCommand) return;
  title.textContent = 'Processing request';
  modeLabel.textContent = 'TASK IN PROGRESS';
  addActivity(`Interpreting: “${cleanCommand}”`);
  input.value = '';
  window.setTimeout(() => {
    title.textContent = 'Command received';
    modeLabel.textContent = 'LOCAL INTELLIGENCE';
    addActivity('Jarvis is ready with a local response.');
  }, 720);
}

nav.addEventListener('click', (event) => {
  const button = event.target.closest('.nav-button');
  if (!button) return;
  document.querySelector('.nav-button.is-active')?.classList.remove('is-active');
  button.classList.add('is-active');
  const module = button.dataset.module;
  title.textContent = `${module} module selected`;
  modeLabel.textContent = `${module.toUpperCase()} ACTIVE`;
  addActivity(`${module} interface initialized.`);
});

quickActionHost.addEventListener('click', (event) => {
  const button = event.target.closest('.action-button');
  if (!button) return;
  executeCommand(button.dataset.prompt);
});

form.addEventListener('submit', (event) => {
  event.preventDefault();
  executeCommand(input.value);
});

setClock();
window.setInterval(setClock, 1000);
addActivity('All systems nominal. Standing by.');
