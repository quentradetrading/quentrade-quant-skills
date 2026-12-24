'use strict';
// Menyalin core/ ke setiap paket agar tiap paket npm berdiri sendiri. --check untuk CI.
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
const check = process.argv.includes('--check');
const files = [
  ['core/installer.js', 'lib/installer.js'],
  ['core/cli.js', 'bin/cli.js'],
  ['core/postinstall.js', 'lib/postinstall.js'],
  ['LICENSE', 'LICENSE'],
  ...['quant-protocol.md', 'orderflow.md', 'quentrade-integration.md', 'exchanges.json']
    .map((f) => [`core/${f}`, `skill/references/${f}`]),
];
let stale = 0;
for (const name of fs.readdirSync(path.join(root, 'packages'))) {
  for (const [from, to] of files) {
    const src = fs.readFileSync(path.join(root, from));
    const dest = path.join(root, 'packages', name, to);
    if (check) {
      if (!fs.existsSync(dest) || !fs.readFileSync(dest).equals(src)) {
        console.error(`tidak sinkron: ${name}/${to}`);
        stale++;
      }
    } else {
      fs.mkdirSync(path.dirname(dest), { recursive: true });
      fs.writeFileSync(dest, src);
      if (to === 'bin/cli.js') fs.chmodSync(dest, 0o755);
    }
  }
}
process.exitCode = stale ? 1 : 0;
