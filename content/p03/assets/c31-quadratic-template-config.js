/* P03-C31 second configuration: quadratic function, technical draft. */
window.FondasiQuadraticTemplate=Object.freeze({
 id:'SMA-TEMPLATE-QUADRATIC-01',
 topic:'fungsi-kuadrat',
 stages:['explore','guided','formative','reflection'],
 title:'Contoh Template — Fungsi Kuadrat SMA',
 explore:'Perhatikan f(x)=x²−4x+3 untuk x∈{0,1,2,3,4}. Tabel menunjukkan keluaran {3,0,−1,0,3}, sehingga range pada domain diskret tersebut adalah {−1,0,3}. Jangan menganggap titik-titik domain diskret membentuk kurva kontinu.',
 guide:'Bandingkan f(1), f(2), dan f(3). Apa yang dapat kamu simpulkan tentang nilai terkecil pada domain yang diberikan? Tunjukkan alasan dari tabel.',
 hints:[
 'Periksa apakah f(2) lebih kecil daripada nilai di baris lain.',
 'Hitung f(0), f(1), f(2), f(3), dan f(4); pada domain diskret ini minimum −1 dicapai ketika x=2. Kesimpulan domain real memerlukan argumen tambahan.'
 ],
 model:{kind:'quadratic',coefficients:[1,-4,3]},
 domain:{kind:'finite',values:[0,1,2,3,4]},
 codomain:{kind:'real'},
 range:{kind:'finite',values:[-1,0,3]},
 example:[[0,3],[1,0],[2,-1],[3,0],[4,3]]
});
