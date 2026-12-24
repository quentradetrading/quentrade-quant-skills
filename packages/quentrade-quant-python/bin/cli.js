#!/usr/bin/env node
'use strict';
const { run } = require('../lib/installer');
try {
  process.exitCode = run(process.argv.slice(2));
} catch (err) {
  console.error(err.message);
  process.exitCode = 1;
}
