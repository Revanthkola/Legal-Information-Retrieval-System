document.addEventListener("DOMContentLoaded", function(){

let input=document.getElementById("user-input")

input.addEventListener("keypress", function(event){

if(event.key==="Enter"){

event.preventDefault()

sendMessage()

}

})

})



async function sendMessage(){

let input=document.getElementById("user-input")

let message=input.value.trim()

if(message==="") return

let chat=document.getElementById("chat-box")

chat.innerHTML+=`
<div class="message-user">
${message}
</div>
`

let response=await fetch("/ask",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
message:message
})

})

let data=await response.json()

if(data.message){

chat.innerHTML+=`
<div class="message-bot">
${data.message}
</div>
`

}else{

chat.innerHTML+=`
<div class="message-bot">

<b>⚖ IPC Section ${data.section}</b><br><br>

<b>Offense:</b> ${data.offense}<br><br>

<b>Description:</b> ${data.description}<br><br>

<b>Punishment:</b> ${data.punishment}

</div>
`

}

input.value=""

chat.scrollTop=chat.scrollHeight

}



function askSuggestion(question){

document.getElementById("user-input").value=question

sendMessage()

}



async function uploadFile(){

let fileInput=document.getElementById("file")

if(fileInput.files.length===0){

alert("Please select a file")

return

}

let file=fileInput.files[0]

let formData=new FormData()

formData.append("file",file)

document.getElementById("summary-box").innerText="Processing document..."

let response=await fetch("/summarize",{

method:"POST",

body:formData

})

let data=await response.json()

document.getElementById("summary-box").innerText=data.summary

}



function clearChat(){

let chat=document.getElementById("chat-box")

chat.innerHTML=""

}



function clearPDF(){

let fileInput=document.getElementById("file")

fileInput.value=""

document.getElementById("summary-box").innerText=""

}