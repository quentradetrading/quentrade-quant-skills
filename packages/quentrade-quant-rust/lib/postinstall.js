'use strict';
// Hanya berjalan pada instalasi global. Tidak pernah menggagalkan npm install.
const pkg = require('../package.json');
if (process.env.npm_config_global === 'true') {
  if (process.env.SUDO_USER) {
    console.log(`Dipasang dengan sudo. Jalankan tanpa sudo: ${pkg.name} install`);
  } else {
    try {
      require('../lib/installer').run(['install']);
    } catch (err) {
      console.log(`Pemasangan otomatis gagal (${err.message}). Jalankan: ${pkg.name} install`);
    }
  }
}
