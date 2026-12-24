'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');

const root = path.resolve(__dirname, '..', 'packages');
for (const name of fs.readdirSync(root)) {
  const { run } = require(path.join(root, name, 'lib', 'installer.js'));
  const home = fs.mkdtempSync(path.join(os.tmpdir(), 'qq-'));
  const env = { home, cwd: home, log: () => {} };
  const at = (...p) => path.join(home, ...p, name, 'SKILL.md');

  assert.strictEqual(run(['install', '--agent', 'all'], env), 0);
  for (const d of [['.claude', 'skills'], ['.agents', 'skills'], ['.cursor', 'skills'],
    ['.config', 'opencode', 'skills'], ['.gemini', 'config', 'skills'], ['.hermes', 'skills']]) {
    assert.ok(fs.existsSync(at(...d)), `${name} ${d.join('/')}`);
  }
  const md = fs.readFileSync(at('.claude', 'skills'), 'utf8');
  assert.ok(md.startsWith(`---\nname: ${name}\n`));
  for (const ref of md.match(/(references|scripts|assets)\/[\w.\-]+/g)) {
    assert.ok(fs.existsSync(path.join(root, name, 'skill', ref)), `${name}: ${ref} hilang`);
  }
  assert.strictEqual(run(['uninstall'], env), 0);
  assert.ok(!fs.existsSync(at('.claude', 'skills')));

  // folder milik pengguna tidak boleh ditimpa atau dihapus
  const own = path.join(home, '.claude', 'skills', name);
  fs.mkdirSync(own, { recursive: true });
  fs.writeFileSync(path.join(own, 'punyaku'), 'x');
  assert.strictEqual(run(['install', '--agent', 'claude'], env), 2);
  assert.strictEqual(run(['uninstall', '--agent', 'claude'], env), 2);
  assert.ok(fs.existsSync(path.join(own, 'punyaku')));

  const project = path.join(home, 'proyek');
  assert.strictEqual(run(['install', '--project'], { ...env, cwd: project }), 0);
  assert.ok(fs.existsSync(path.join(project, '.agents', 'skills', name, 'SKILL.md')));
  assert.throws(() => run(['install', '--agent', 'x'], env));
  fs.rmSync(home, { recursive: true, force: true });
}
console.log('installer ok');
