const modelSelect=document.querySelector("#model"),yearSelect=document.querySelector("#year");
const form=document.querySelector("#car-form"),button=document.querySelector("#submit"),result=document.querySelector("#result");
async function loadOptions(){
 const response=await fetch("/options"); if(!response.ok) throw new Error("Could not load car options.");
 const data=await response.json();
 modelSelect.innerHTML=data.models.map(x=>`<option value="${x}">${x}</option>`).join("");
 yearSelect.innerHTML=Array.from({length:data.year_max-data.year_min+1},(_,i)=>data.year_max-i)
   .map(y=>`<option value="${y}" ${y===2014?"selected":""}>${y}</option>`).join("");
}
form.addEventListener("submit",async event=>{
 event.preventDefault();button.disabled=true;button.textContent="Calculating…";result.hidden=true;
 try{
  const payload={model:modelSelect.value,year:Number(yearSelect.value),
    km:Number(document.querySelector("#km").value),fuel:document.querySelector("#fuel").value};
  const response=await fetch("/predict",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
  const data=await response.json();if(!response.ok)throw new Error(data.detail||"Request failed.");
  result.innerHTML=`<h2>ESTIMATED PRICE</h2><div class="price">PKR ${data.estimate_lakh.toFixed(2)} lakh</div><p>${data.warning}</p>`;
  result.hidden=false;
 }catch(error){result.innerHTML=`<p>${error.message}</p>`;result.hidden=false;}
 finally{button.disabled=false;button.innerHTML='Estimate car price <span>→</span>';}
});
loadOptions().catch(error=>{modelSelect.innerHTML='<option>Unable to load options</option>';});
