const test=require('node:test');const assert=require('node:assert/strict');const {analyze,makeReport}=require('./header-review');
test('header names are case insensitive and status line is ignored',()=>{const r=analyze('HTTP/1.1 200 OK\nx-content-type-options: nosniff\nCONTENT-SECURITY-POLICY: default-src self',true);assert.equal(r.headers,2);assert.equal(r.results[0].present,true);assert.equal(r.results[1].present,true)});
test('report-only policy is not an enforcement policy',()=>{const r=analyze('Content-Security-Policy-Report-Only: default-src self',false);assert.equal(r.results[0].present,false);assert.equal(r.results.length,5)});
test('values are not returned in results',()=>{const r=analyze('Set-Cookie: session=private-value',true);assert.ok(!JSON.stringify(r).includes('private-value'));assert.equal(r.results.at(-1).present,false)});

test('flags unexpected nosniff and framing values',()=>{const r=analyze('X-Content-Type-Options: wrong\nX-Frame-Options: ALLOW',false);assert.match(r.results.find(x=>x.title==='X-Content-Type-Options').message,/not exactly nosniff/);assert.match(r.results.find(x=>x.title==='X-Frame-Options').message,/not DENY/)});
test('explains HSTS max-age zero and missing max-age',()=>{assert.match(analyze('Strict-Transport-Security: max-age=0',true).results.at(-1).message,/zero/);assert.match(analyze('Strict-Transport-Security: includeSubDomains',true).results.at(-1).message,/not found/)});

test('export omits raw headers and sensitive values',()=>{const r=makeReport('Set-Cookie: session=private-value',true);assert.ok(!JSON.stringify(r).includes('private-value'));assert.equal(r.header_count,1);assert.equal(r.https_selected,true)});
