const $=s=>document.querySelector(s);let previousFrame=null,cameraTimer=null,audioContext=null;
const labels={thalamus:'Thalamus / router',vision:'Vizuální varieta',auditory:'Sluchové pole',amygdala:'Amygdala / riziko',hippocampus:'Hippocampus / paměť',prefrontal:'Prefrontální workspace',basal_ganglia:'Výběr akce',speech:'Řeč',motor:'Motorický návrh'};
async function post(path,data={}){const r=await fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});if(!r.ok)throw new Error((await r.json()).error);return r.json()}
function meter(name,value){return `<div><div class="meter-label"><span>${labels[name]||name}</span><span>${value.toFixed(2)}</span></div><div class="track"><div class="fill" style="width:${value*100}%"></div></div></div>`}
function render(s){$('#uptime').textContent=`${s.uptime_s} s`;$('#centers').innerHTML=Object.entries(s.centers).map(([k,v])=>meter(k,v)).join('');$('#chemistry').innerHTML=Object.entries(s.chemistry).map(([k,v])=>`<div class="chem"><strong>${k} · ${v.toFixed(2)}</strong><input type="range" min="0" max="1" step="0.01" value="${v}" disabled></div>`).join('');$('#console').innerHTML=s.events.map(e=>`<div class="event"><time>${e.time.slice(11,19)}</time><b>${e.source}</b>${escapeHtml(e.message)}</div>`).join('');const danger=s.centers.amygdala;const ages=s.sensor_age_ms||{};const seen=[ages.vision?.motion,ages.audio?.rms,ages.audio?.onset].some(age=>Number.isFinite(age)&&age<=s.sensor_ttl_ms);$('#headline').textContent=danger>.45?'Zvýšená senzorická aktivita.':seen?'Přijímám senzorické údaje.':'Čekám na aktuální senzorické údaje.';$('#subline').textContent=`Návrh akce: ${s.action.type} · jistota ${s.action.confidence.toFixed(2)} · nikdy nevykonáno`;const v=s.sensors.vision,a=s.sensors.audio;$('#redGreen').textContent=`R−G ${signed(v.red_green)}`;$('#blueYellow').textContent=`B−Y ${signed(v.blue_yellow)}`;$('#luminance').textContent=`jas ${v.luminance.toFixed(2)}`;$('#motion').textContent=`pohyb ${v.motion.toFixed(2)}`;$('#audioRms').textContent=`energie ${a.rms.toFixed(2)}`;$('#audioOnset').textContent=`onset ${a.onset.toFixed(2)}`;$('#audioBands').textContent=`L/M/H ${a.low.toFixed(2)}/${a.mid.toFixed(2)}/${a.high.toFixed(2)}`}
function signed(v){return `${v>=0?'+':''}${v.toFixed(2)}`}
function escapeHtml(t){const d=document.createElement('div');d.textContent=t;return d.innerHTML}
async function poll(){try{render(await (await fetch('/api/state',{cache:'no-store'})).json())}catch(e){$('#headline').textContent='Server není dostupný.'}}
function visionSample(pixels, width, height, previous) {
  const cells = Array.from({ length: 64 }, () => [0, 0, 0, 0, 0]);
  const frame = new Float32Array(width * height);
  let r = 0, g = 0, b = 0, movement = 0;
  for (let i = 0; i < frame.length; i++) {
    const red = pixels[i * 4] / 255;
    const green = pixels[i * 4 + 1] / 255;
    const blue = pixels[i * 4 + 2] / 255;
    const luminance = 0.2126 * red + 0.7152 * green + 0.0722 * blue;
    frame[i] = luminance;
    const delta = previous ? Math.abs(luminance - previous[i]) : 0;
    const x = Math.floor((i % width) * 8 / width);
    const y = Math.floor(Math.floor(i / width) * 8 / height);
    const cell = cells[y * 8 + x];
    cell[0] += red - green;
    cell[1] += blue - (red + green) / 2;
    cell[2] += luminance;
    cell[3] += delta;
    cell[4]++;
    r += red;
    g += green;
    b += blue;
    movement += delta;
  }
  const motion = average => Math.min(1, average * 255 / 50);
  const grid = cells.flatMap(([rg, by, light, delta, count]) => (
    [rg / count, by / count, light / count, motion(delta / count)]
  ));
  const size = frame.length;
  return { frame, payload: { r: r / size, g: g / size, b: b / size, motion: motion(movement / size), grid } };
}

async function startCamera() {
  const stream = await navigator.mediaDevices.getUserMedia({ video: true });
  const video = $('#camera');
  video.srcObject = stream;
  await video.play();
  $('#cameraStatus').textContent = 'aktivní';
  $('#cameraButton').disabled = true;
  const canvas = $('#sample');
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  cameraTimer = setInterval(async () => {
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
    const pixels = ctx.getImageData(0, 0, canvas.width, canvas.height).data;
    const { frame, payload } = visionSample(pixels, canvas.width, canvas.height, previousFrame);
    previousFrame = frame;
    await post('/api/sensor/vision', payload);
  }, 600);
}
async function startMic() {
  const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  audioContext = new AudioContext();
  const source = audioContext.createMediaStreamSource(stream);
  const bands = [
    { name: 'low', from: 60, to: 300, size: 8192 },
    { name: 'mid', from: 300, to: 3000, size: 2048 },
    { name: 'high', from: 3000, to: 10000, size: 512 }
  ].map(spec => {
    const analyser = audioContext.createAnalyser();
    analyser.fftSize = spec.size;
    analyser.smoothingTimeConstant = 0;
    source.connect(analyser);
    return { ...spec, analyser, bins: new Uint8Array(analyser.frequencyBinCount) };
  });
  const fast = bands[2].analyser;
  const wave = new Float32Array(fast.fftSize);
  let previousRms = 0;
  const button = $('#micButton');
  button.disabled = true;

  async function sample() {
    try {
      fast.getFloatTimeDomainData(wave);
      const energy = wave.reduce((sum, value) => sum + value * value, 0);
      const rms = Math.min(1, Math.sqrt(energy / wave.length) * 4);
      const payload = {
        rms, onset: Math.min(1, Math.max(0, rms - previousRms) * 5),
        timing: {
          sample_rate_hz: audioContext.sampleRate,
          window_samples: Object.fromEntries(bands.map(({ name, size }) => [name, size])),
        },
      };
      previousRms = rms;
      for (const { name, from, to, size, analyser, bins } of bands) {
        analyser.getByteFrequencyData(bins);
        const hzPerBin = audioContext.sampleRate / size;
        const first = Math.ceil(from / hzPerBin);
        const end = Math.min(bins.length, Math.ceil(to / hzPerBin));
        let total = 0;
        for (let i = first; i < end; i++) total += bins[i];
        payload[name] = end > first ? total / (end - first) / 255 : 0;
      }
      await post('/api/sensor/audio', payload);
      setTimeout(sample, 80);
    } catch (error) {
      stream.getTracks().forEach(track => track.stop());
      await audioContext.close();
      button.disabled = false;
      alert(error.message);
    }
  }
  await sample();
}
$('#cameraButton').onclick=()=>startCamera().catch(e=>alert(e.message));$('#micButton').onclick=()=>startMic().catch(e=>alert(e.message));$('#snapshotButton').onclick=()=>post('/api/snapshot').then(x=>alert(`Uloženo: ${x.path}`));$('#chemicalButton').onclick=()=>post('/api/chemistry',{chemical:$('#chemical').value,operation:'impulse',value:Number($('#chemicalValue').value)});$('#speakButton').onclick=()=>post('/api/speak',{text:$('#speechText').value});
['dopamine','serotonin','noradrenaline','acetylcholine','cortisol','energy','fatigue'].forEach(x=>$('#chemical').add(new Option(x,x)));poll();setInterval(poll,1000);

