/* P03-C43: draft only. Never load into the student template without a separate gate. */
window.FondasiRationalPrototype=Object.freeze({
 id:'SMA-TEMPLATE-RATIONAL-01',
 topic:'fungsi-rasional',
 stages:['explore','guided','formative','reflection'],
 title:'Prototipe — Fungsi Rasional SMA',
 explore:'Untuk f(x)=2/(x−1)+3, x=1 tidak termasuk domain karena penyebut nol. Bandingkan domain diskret {−1,0,2,3} dengan domain real selain 1.',
 guide:'Hitung nilai f(x) pada empat anggota domain diskret, kemudian jelaskan mengapa 3 tidak termasuk range jika domainnya seluruh bilangan real selain 1.',
 hints:['Periksa penyebut x−1 sebelum melakukan pembagian.','Dari f(x)=3 diperoleh 2/(x−1)=0; apakah mungkin untuk x yang diperbolehkan?'],
 model:{kind:'shifted-reciprocal',a:2,h:1,k:3},
 domain:{kind:'finite',values:[-1,0,2,3]},
 codomain:{kind:'real'},
 range:{kind:'finite',values:[1,2,4,5]},
 example:[[-1,2],[0,1],[2,5],[3,4]]
});
