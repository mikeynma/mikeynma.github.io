// The visitor counter for the hub and every game and demo page (each loads /count.js, so this is the
// only place to set it up, change it or turn it off). GoatCounter: no cookies.
// CODE is the first part of the counter's address, CODE.goatcounter.com. Empty: nothing is loaded.
(function () {
  var CODE = 'mikeynma';
  if (!CODE || location.hostname !== 'mikeynma.github.io') return;
  // Count downloads too, as "download: the file's name".
  document.querySelectorAll('a[href]').forEach(function (a) {
    var file = a.pathname.split('/').pop();
    if (/\.(nex|zip|tap|tzx|pdf)$/i.test(file)) {
      a.dataset.goatcounterClick = a.dataset.goatcounterTitle = 'download: ' + file;
    }
  });
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.dataset.goatcounter = 'https://' + CODE + '.goatcounter.com/count';
  document.head.appendChild(s);
})();
