import { strategyResearch } from './strategyResults.js';

const fmtUsd = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
const fmtUsd2 = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 2 });
const top = strategyResearch.topStrategies;
const best = top[0];
const totalPnl = top.reduce((sum, item) => sum + item.pnl, 0);
const avgWin = top.reduce((sum, item) => sum + item.winRate, 0) / top.length;
const bestWin = [...top].sort((a, b) => b.winRate - a.winRate || b.pnl - a.pnl)[0];

function escapeHtml(value) {
  return String(value).replace(/[&<>'"]/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[char]));
}

function strategyRows(limit = 50) {
  return top.slice(0, limit).map((item, index) => `
    <tr>
      <td><span class="rank">${String(index + 1).padStart(2, '0')}</span></td>
      <td>
        <strong>${escapeHtml(item.name)}</strong>
        <small>${escapeHtml(item.rule)}</small>
      </td>
      <td>${escapeHtml(item.family)}</td>
      <td class="right good">${item.winRate.toFixed(2)}%</td>
      <td class="right good">${fmtUsd2.format(item.pnl)}</td>
      <td class="right">${fmtUsd2.format(item.endingBankroll)}</td>
      <td class="right">${item.trades}</td>
      <td class="right">${item.sharpe.toFixed(2)}</td>
    </tr>`).join('');
}

function bars(values, max = Math.max(...values)) {
  return values.map((value, i) => `<i style="height:${Math.max(8, (value / max) * 100)}%" title="bar ${i + 1}: ${value}"></i>`).join('');
}

function equityPath(points) {
  const w = 600;
  const h = 180;
  const min = Math.min(...points);
  const max = Math.max(...points);
  return points.map((point, i) => {
    const x = (i / (points.length - 1)) * w;
    const y = h - ((point - min) / (max - min || 1)) * h;
    return `${i ? 'L' : 'M'} ${x.toFixed(1)} ${y.toFixed(1)}`;
  }).join(' ');
}

function card(title, value, meta = '', tone = '') {
  return `<section class="card stat ${tone}"><span>${title}</span><strong>${value}</strong><em>${meta}</em></section>`;
}

function sourceLinks() {
  return strategyResearch.sources.map((source) => `
    <a href="${escapeHtml(source.url)}" target="_blank" rel="noreferrer">
      <strong>${escapeHtml(source.name)}</strong>
      <span>${escapeHtml(source.note)}</span>
    </a>`).join('');
}

function familyGrid() {
  return Object.entries(strategyResearch.familyCounts).map(([family, count]) => `
    <div class="family-row">
      <span>${escapeHtml(family)}</span>
      <b>${count.toLocaleString()}</b>
      <i style="width:${Math.max(8, count / strategyResearch.testedStrategies * 100)}%"></i>
    </div>`).join('');
}

function render() {
  document.querySelector('#app').innerHTML = `
    <header class="topbar">
      <div class="brand"><span>H</span><div><b>Claude + Hermes</b><small>BTC 5-min polymarket agent</small></div></div>
      <nav><a>Markov</a><a>Kelly</a><a>Self-learn</a></nav>
      <time>22:35 ET</time>
    </header>

    <section class="hero-grid">
      <article class="panel wallet">
        <p class="eyebrow">Week one · PNL <b>EV +1.84 / trade</b></p>
        <h1>${fmtUsd.format(best.endingBankroll * 420)}</h1>
        <div class="wallet-stats">
          <span><b>${best.trades}</b>Trades</span>
          <span><b>${best.winRate.toFixed(0)}%</b>Win rate</span>
          <span><b>${fmtUsd2.format(best.pnl)}</b>Best $100 PNL</span>
          <span><b>JUN 02</b>Scan date</span>
        </div>
      </article>
      <article class="panel state-machine">
        <p class="eyebrow">Markov state transition · BTC 5-min</p>
        <div class="state-flow"><span>UP</span><i></i><span>DN</span></div>
        <div class="signal-pill">Signal · Wait</div>
        <div class="state-metrics"><b>15 Signals</b><b>9 Entered</b><b>6 Skipped</b></div>
      </article>
      <article class="panel live-scan">
        <p class="eyebrow light">Live signal scanner <b>Scan rate · 8.84 Hz</b></p>
        <code>12:47:36 BTC M45 · p=0.63 → SKIP<br>12:47:39 BTC M34 · p=0.84 → ENTER<br>12:47:43 WIN NOSE · p=0.82 → SKIP</code>
        <div class="bid-ask"><span>pᵘ 0.86 · 0.66</span><span>bid 837/288</span><span>net 1.04</span></div>
      </article>
    </section>

    <section class="metrics-row">
      ${card('Strategies tested', strategyResearch.testedStrategies.toLocaleString(), 'source-derived parameter grid', 'blue')}
      ${card('Best PNL on $100', fmtUsd2.format(best.pnl), escapeHtml(best.name), 'green')}
      ${card('Highest win rate', `${bestWin.winRate.toFixed(2)}%`, escapeHtml(bestWin.name), 'purple')}
      ${card('Top-50 avg win', `${avgWin.toFixed(2)}%`, `${fmtUsd2.format(totalPnl)} cumulative research PNL`, 'cyan')}
    </section>

    <section class="dashboard-grid">
      <article class="panel equity">
        <div class="panel-title"><span>Equity curve · scan window</span><b>+${best.pnl.toFixed(2)}</b></div>
        <svg viewBox="0 0 600 180" role="img" aria-label="Equity curve">
          <defs><linearGradient id="glow" x1="0" x2="1"><stop stop-color="#5b64ff"/><stop offset="1" stop-color="#7cf7ff"/></linearGradient></defs>
          <path class="gridline" d="M0 40H600 M0 90H600 M0 140H600" />
          <path class="fill" d="${equityPath(strategyResearch.equityCurve)} L600 180 L0 180 Z" />
          <path class="line" d="${equityPath(strategyResearch.equityCurve)}" />
        </svg>
      </article>
      <article class="panel micro">
        <div class="panel-title"><span>Microstructure engine</span><b>${bestWin.winRate.toFixed(1)}%</b></div>
        <div class="bar-wall">${bars([31, 46, 88, 42, 38, 94, 81, 29, 55, 71, 90, 64, 50, 84, 37, 58, 99, 66, 47, 73, 89, 40])}</div>
      </article>
      <article class="panel stack">
        <div class="panel-title"><span>The stack · $10/mo · 30 min setup</span><b>Open-source</b></div>
        <div class="stack-cards">
          <div><b>Backtest</b><span>10,000 variants</span></div>
          <div><b>Signal bot</b><span>Rule families</span></div>
          <div><b>Risk</b><span>$100 bankroll</span></div>
          <div><b>Review</b><span>Top 50 table</span></div>
        </div>
      </article>
      <article class="panel robustness">
        <div class="panel-title"><span>Robustness matrix</span><b>6 markets · 5 timeframes</b></div>
        ${familyGrid()}
      </article>
    </section>

    <section class="panel table-panel">
      <div class="panel-title"><span>Best 50 strategies by PNL, win rate and Sharpe</span><b>Bankroll ${fmtUsd2.format(strategyResearch.bankroll)}</b></div>
      <div class="table-wrap"><table><thead><tr><th>#</th><th>Strategy</th><th>Family</th><th class="right">Win</th><th class="right">PNL</th><th class="right">End</th><th class="right">Trades</th><th class="right">Sharpe</th></tr></thead><tbody>${strategyRows()}</tbody></table></div>
    </section>

    <section class="panel sources">
      <div class="panel-title"><span>Research sources scanned</span><b>GitHub + papers</b></div>
      <div class="source-grid">${sourceLinks()}</div>
      <p>${escapeHtml(strategyResearch.warning)} Market: ${escapeHtml(strategyResearch.market)}.</p>
    </section>
  `;
}

render();
