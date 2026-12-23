/* P03-C30 illustrative configuration; not an approved student unit. */
window.FondasiUnitTemplate=Object.freeze({
  id:'SMA-TEMPLATE-LINEAR-01',
  topic:'fungsi-linear',
  stages:['explore','guided','formative','reflection'],
  title:'Contoh Template — Fungsi Linear SMA',
  explore:'Perhatikan f(x)=2x+1. Bandingkan perubahan f(x) saat x bertambah satu. Domain contoh pada tabel adalah {−1,0,1}, bukan seluruh domain real.',
  guide:'Apa hubungan kenaikan x sebesar satu dengan perubahan nilai f(x)? Jelaskan berdasarkan tabel.',
  hints:[
    'Bandingkan f(0)−f(−1) dan f(1)−f(0).',
    'Pada fungsi f(x)=mx+k, selisih f(x+1)−f(x) sama dengan m. Uji menggunakan angka pada tabel.'
  ],
  model:{kind:'linear',coefficients:[2,1]},
  domain:{kind:'finite',values:[-1,0,1]},
  codomain:{kind:'real'},
  range:{kind:'finite',values:[-1,1,3]},
  example:[[-1,-1],[0,1],[1,3]]
});
