/* Coverage map: MapLibre GL + OpenFreeMap tiles, in the site's palette. */
(function(){
  var C = { land:'#f4f2f0', water:'#d9dfe3', park:'#e8ebe4', road:'#ffffff', roadMajor:'#efc3ca', motorway:'#e3a5af', building:'#e8e4e1', label:'#5f5f5f', boundary:'#c9c3c0' };
  var el = document.getElementById('map');
  var data = JSON.parse(document.getElementById('map-data').textContent);
  var map = new maplibregl.Map({
    container: el,
    style: 'https://tiles.openfreemap.org/styles/positron',
    bounds: data.bounds,
    fitBoundsOptions: {padding: 30},
    attributionControl: {compact: true},
    cooperativeGestures: true
  });
  var touched = false;
  map.on('mousedown', function(){ touched = true; });
  map.on('touchstart', function(){ touched = true; });
  if (window.innerWidth > 760) map.addControl(new maplibregl.NavigationControl({showCompass:false}), 'top-right');

  map.on('load', function(){
    map.getStyle().layers.forEach(function(l){
      var id = l.id, t = l.type;
      try {
        if (t === 'background') map.setPaintProperty(id, 'background-color', C.land);
        else if (/water/.test(id) && t === 'fill') map.setPaintProperty(id, 'fill-color', C.water);
        else if (/park|landcover|landuse/.test(id) && t === 'fill') map.setPaintProperty(id, 'fill-color', C.park);
        else if (/building/.test(id) && t === 'fill') map.setPaintProperty(id, 'fill-color', C.building);
        else if (t === 'line' && /motorway/.test(id)) map.setPaintProperty(id, 'line-color', C.motorway);
        else if (t === 'line' && /trunk|primary/.test(id)) map.setPaintProperty(id, 'line-color', C.roadMajor);
        else if (t === 'line' && /boundary/.test(id)) map.setPaintProperty(id, 'line-color', C.boundary);
        else if (t === 'symbol' && /place|label_(city|town|village|other)/.test(id)) map.setLayoutProperty(id, 'visibility', 'none');
      } catch(e){}
    });
  });

  /* towns they name as coverage */
  data.towns.forEach(function(t){
    var d = document.createElement('div'); d.className = 'pin-town'; d.textContent = t.name;
    new maplibregl.Marker({element: d, anchor: 'center', offset: t.off || [0, 0]}).setLngLat([t.lon, t.lat]).addTo(map);
  });
  /* filmed developments (postcode district centres) */
  data.tapes.forEach(function(t){
    var a = document.createElement('a'); a.className = 'pin-tape'; a.href = t.url; a.target = '_blank'; a.rel = 'noopener';
    a.textContent = t.n; a.title = t.label; a.setAttribute('aria-label', t.label);
    new maplibregl.Marker({element: a, anchor: 'center'}).setLngLat([t.lon, t.lat]).addTo(map);
  });
  /* the office, with the 遷居 wordmark as the pin */
  var o = document.createElement('div'); o.className = 'pin-office';
  o.innerHTML = '<span class="b">遷居<small>HK 2 UK</small></span><span class="stem"></span>';
  new maplibregl.Marker({element: o, anchor: 'bottom'}).setLngLat([data.office.lon, data.office.lat]).addTo(map);

  window.addEventListener('resize', function(){ if (!touched) map.fitBounds(data.bounds, {padding: 30, animate: false}); });
  el.closest('.mapbox').classList.add('live');
})();
