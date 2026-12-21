/* Offline learning tool: parses strings; never visits or fetches URLs. */
(function (root, factory) {
  const api = factory();
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) root.URLTriage = api;
})(typeof window !== 'undefined' ? window : null, function () {
  'use strict';
  function inspect(raw) {
    const input = raw.trim();
    if (!input || input.length > 4096 || /[\u0000-\u001f\u007f]/.test(input)) return {valid:false, error:'Enter a URL under 4,097 characters without control characters.'};
    let url;
    try { url = new URL(input); } catch { return {valid:false, error:'Enter a complete HTTP or HTTPS URL.'}; }
    if (!['http:', 'https:'].includes(url.protocol)) return {valid:false, error:'Only HTTP and HTTPS URLs are supported.'};
    const signals = [];
    if (url.protocol === 'http:') signals.push('HTTP does not encrypt the connection. HTTPS alone does not establish trust.');
    if (url.username || url.password) signals.push('Text before @ is user information, not the destination host.');
    if (/^\d+\.\d+\.\d+\.\d+$/.test(url.hostname) || url.hostname.startsWith('[')) signals.push('The destination uses an IP address instead of a domain name.');
    if (url.hostname.includes('xn--')) signals.push('The hostname contains an internationalized label. Check for lookalike characters.');
    if (url.hostname.split('.').length >= 5) signals.push('The destination contains many hostname labels. Read the host carefully.');
    if (input.length > 120) signals.push('This is a long URL. Inspect the complete destination.');
    if (url.port) signals.push('A non-default port is present. Verify that it is expected.');
    if ([...url.searchParams.keys()].some(k => /^(token|key|api_key|password|secret|code)$/i.test(k))) signals.push('The query may contain sensitive information. Avoid sharing the complete URL.');
    const shorteners = new Set(['bit.ly','tinyurl.com','t.co','shorturl.at','is.gd']);
    if (shorteners.has(url.hostname.toLowerCase())) signals.push('This is a known shortening service. The final destination is not inspected by this tool.');
    return {valid:true, host:url.hostname, protocol:url.protocol.slice(0,-1).toUpperCase(), port:url.port || 'default', defangedHost:url.hostname.replace(/\./g, '[.]').replace(/:/g, '[:]'), signals};
  }
  return {inspect};
});
