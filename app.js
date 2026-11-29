const form=document.getElementById('predictForm');
const result=document.getElementById('result');
const submitBtn=document.getElementById('submitBtn');
const fillSelect=(id,items)=>{const el=document.getElementById(id);el.innerHTML=items.map(v=>`<option value="${v}">${v}</option>`).join('')};
async function loadOptions(){
 try{
  const res=await fetch('/api/options'); if(!res.ok) throw new Error('Could not load options');
  const o=await res.json(); fillSelect('city',o.cities); fillSelect('propertyType',o.property_types); fillSelect('facing',o.facings);
  document.getElementById('amenityOptions').innerHTML=o.amenities.map(a=>`<label><input type="checkbox" name="amenities" value="${a}">${a}</label>`).join('');
 }catch(e){result.className='result show';result.textContent='Could not load property options. Please refresh the page.';}
}
form.addEventListener('submit',async e=>{
 e.preventDefault(); result.className='result'; result.textContent='';
 const f=new FormData(form);
 const payload={
  city:f.get('city'),property_type:f.get('property_type'),bhk:f.get('bhk'),size_sqft:f.get('size_sqft'),
  floor_no:f.get('floor_no'),age:f.get('age'),furnished_status:f.get('furnished_status'),transport:f.get('transport'),
  facing:f.get('facing'),parking:f.get('parking'),security:f.get('security'),nearby_schools:f.get('nearby_schools'),
  nearby_hospitals:f.get('nearby_hospitals'),amenities:f.getAll('amenities')
 };
 submitBtn.disabled=true;submitBtn.innerHTML='Calculating…';
 try{
  const res=await fetch('/api/predict',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
  const data=await res.json();if(!res.ok||!data.success)throw new Error(data.error||'Prediction failed');
  result.className='result show';
  result.innerHTML=`<small>YOUR ESTIMATED PROPERTY VALUE</small><strong>₹ ${Number(data.price_lakhs).toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2})} Lakhs</strong><p>Model-based estimate · Indicative only</p>`;
 }catch(err){result.className='result show';result.innerHTML=`<strong style="font-size:18px">Unable to calculate</strong><p>${err.message}</p>`;}
 finally{submitBtn.disabled=false;submitBtn.innerHTML='Calculate my estimate <span>↗</span>';}
});
document.getElementById('menuBtn').addEventListener('click',()=>document.getElementById('navLinks').classList.toggle('open'));
document.querySelectorAll('#navLinks a').forEach(a=>a.addEventListener('click',()=>document.getElementById('navLinks').classList.remove('open')));
loadOptions();
