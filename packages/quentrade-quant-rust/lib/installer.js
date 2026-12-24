'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');

const MARKER = '.quentrade-skill.json';
const pkgDir = path.resolve(__dirname, '..');
const pkg = require(path.join(pkgDir, 'package.json'));
const source = path.join(pkgDir, 'skill');

function agents(home) {
  const j = (...p) => path.join(home, ...p);
  return {
    claude: { detect: j('.claude'), dir: j('.claude', 'skills') },
    codex: { detect: j('.codex'), dir: j('.agents', 'skills') },
    cursor: { detect: j('.cursor'), dir: j('.cursor', 'skills') },
    opencode: { detect: j('.config', 'opencode'), dir: j('.config', 'opencode', 'skills') },
    antigravity: { detect: j('.gemini'), dir: j('.gemini', 'config', 'skills') },
    hermes: { detect: j('.hermes'), dir: j('.hermes', 'skills') },
  };
}

function parse(argv) {
  const o = { cmd: 'help', agents: null, project: false, dryRun: false, force: false };
  const rest = [...argv];
  if (rest[0] && !rest[0].startsWith('-')) o.cmd = rest.shift();
  while (rest.length) {
    const a = rest.shift();
    if (a === '--project') o.project = true;
    else if (a === '--dry-run') o.dryRun = true;
    else if (a === '--force') o.force = true;
    else if (a === '--agent' && rest[0]) o.agents = rest.shift().split(',');
    else if (a === '--help' || a === '-h') o.cmd = 'help';
    else throw new Error(`Argumen tidak dikenal: ${a}`);
  }
  return o;
}

function targets(o, home, cwd) {
  if (o.project) {
    if (o.agents) throw new Error('--project tidak bisa digabung dengan --agent');
    return [
      { name: 'claude (project)', dir: path.join(cwd, '.claude', 'skills') },
      { name: 'agents (project)', dir: path.join(cwd, '.agents', 'skills') },
    ];
  }
  const all = agents(home);
  let names;
  if (o.agents) {
    names = o.agents.includes('all') ? Object.keys(all) : o.agents;
    for (const n of names) {
      if (!all[n]) throw new Error(`Agent tidak dikenal: ${n}. Pilihan: ${Object.keys(all).join(', ')}, all`);
    }
  } else if (o.cmd === 'install') {
    names = Object.keys(all).filter((n) => fs.existsSync(all[n].detect));
    if (!names.length) names = ['claude', 'codex'];
  } else {
    names = Object.keys(all);
  }
  return names.map((n) => ({ name: n, dir: all[n].dir }));
}

const owned = (dir) => fs.existsSync(path.join(dir, MARKER));

function run(argv, env = {}) {
  const home = env.home || os.homedir();
  const cwd = env.cwd || process.cwd();
  const log = env.log || console.log;
  const o = parse(argv);

  if (o.cmd === 'help') {
    log(`${pkg.name} ${pkg.version}

  ${pkg.name} install   [--agent claude,codex,cursor,opencode,antigravity,hermes,all] [--project] [--dry-run] [--force]
  ${pkg.name} uninstall [--agent ...] [--project] [--dry-run]
  ${pkg.name} status    [--project]`);
    return 0;
  }
  if (!['install', 'uninstall', 'status'].includes(o.cmd)) throw new Error(`Perintah tidak dikenal: ${o.cmd}`);

  let failed = 0;
  for (const t of targets(o, home, cwd)) {
    const dest = path.join(t.dir, pkg.name);
    const exists = fs.existsSync(dest);
    if (o.cmd === 'status') {
      const v = owned(dest) ? JSON.parse(fs.readFileSync(path.join(dest, MARKER), 'utf8')).version : null;
      log(`${t.name.padEnd(18)} ${exists ? (v ? `terpasang ${v}` : 'ada, bukan dari paket ini') : 'belum terpasang'}  ${dest}`);
      continue;
    }
    if (exists && !owned(dest) && !(o.cmd === 'install' && o.force)) {
      log(`lewati  ${t.name}: ${dest} bukan buatan paket ini${o.cmd === 'install' ? ' (pakai --force untuk menimpa)' : ''}`);
      failed++;
      continue;
    }
    if (o.cmd === 'uninstall' && !exists) continue;
    if (o.dryRun) {
      log(`dry-run ${o.cmd} ${t.name}: ${dest}`);
      continue;
    }
    fs.rmSync(dest, { recursive: true, force: true });
    if (o.cmd === 'install') {
      fs.mkdirSync(t.dir, { recursive: true });
      fs.cpSync(source, dest, { recursive: true });
      fs.writeFileSync(path.join(dest, MARKER), JSON.stringify({ name: pkg.name, version: pkg.version }) + '\n');
      log(`ok      ${t.name}: ${dest}`);
    } else {
      log(`hapus   ${t.name}: ${dest}`);
    }
  }
  return failed ? 2 : 0;
}

module.exports = { run };
