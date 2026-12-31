// Lets the device logbook open without a connection (see haccp-sw.js).
if ('serviceWorker' in navigator) navigator.serviceWorker.register('haccp-sw.js').catch(function () {});
