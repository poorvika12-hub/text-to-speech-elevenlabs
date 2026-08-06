const textarea = document.getElementById("text");
const count = document.getElementById("count");

textarea.addEventListener("input", () => {

count.innerHTML = textarea.value.length;

});

function clearText(){

textarea.value="";

count.innerHTML=0;

document.getElementById("player").src="";

document.getElementById("result").style.display="none";

}

async function generateSpeech(){

const text = textarea.value.trim();

if(text==""){

alert("Please enter some text.");

return;

}

document.getElementById("loading").style.display="block";

const formData = new FormData();

formData.append("text",text);

const response = await fetch("/generate",{

method:"POST",

body:formData

});

document.getElementById("loading").style.display="none";

if(!response.ok){

const err=await response.text();

alert(err);

return;

}

const blob=await response.blob();

const url=URL.createObjectURL(blob);

const player=document.getElementById("player");

player.src=url;

player.play();

document.getElementById("download").href=url;

document.getElementById("result").style.display="block";

}