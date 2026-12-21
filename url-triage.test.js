const test = require('node:test');
const assert = require('node:assert/strict');
const {inspect} = require('./url-triage');
test('reveals actual destination and relevant signals',()=>{const r=inspect('http://trusted.example@192.0.2.1/login');assert.equal(r.host,'192.0.2.1');assert.equal(r.signals.length,3)});
test('rejects invalid URLs and unsupported schemes',()=>{for(const s of ['hello','javascript:alert(1)','file:///tmp/x']) assert.equal(inspect(s).valid,false)});
test('reports punycode and nondefault ports',()=>{const r=inspect('https://xn--e1afmkfd.example:8443/');assert.equal(r.valid,true);assert.equal(r.signals.length,2)});
test('benign-looking URL has no safe verdict',()=>{const r=inspect('https://example.com/');assert.deepEqual(r.signals,[]);assert.equal(r.safe,undefined)});

test('marks a known shortener and produces a defanged hostname',()=>{const r=inspect('https://bit.ly/example');assert.equal(r.defangedHost,'bit[.]ly');assert.ok(r.signals.some(x=>x.includes('shortening service')))});

test('warns when a query may contain sensitive information',()=>{const r=inspect('https://example.com/?token=fictional');assert.ok(r.signals.some(x=>x.includes('sensitive information')));assert.ok(!JSON.stringify(r).includes('fictional'))});
