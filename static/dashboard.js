function skinDetect(){
    let f = new FormData();
    let fileInput = document.getElementById("skinImage");
    if(fileInput.files.length === 0) return alert("لطفا ابتدا یک عکس انتخاب کنید");
    
    f.append("image", fileInput.files[0]);
    fetch("/skin", {method: "POST", body: f})
    .then(r => r.json()).then(d => {
        document.getElementById("skinResult").innerText = `${d.diagnosis} (${d.confidence}%)`;
        document.getElementById("skinBar").style.width = d.confidence + "%";
    });
}

function dosage(){
    let f = new FormData();
    f.append("geneA", document.getElementById("geneA").value);
    f.append("geneB", document.getElementById("geneB").value);
    f.append("weight", document.getElementById("weight").value);
    
    fetch("/dosage", {method: "POST", body: f})
    .then(r => r.json()).then(d => {
        document.getElementById("doseResult").innerText = "دوز پیشنهادی: " + d.dose + " mg";
    });
}

function askAI(){
    let msg = document.getElementById("aiMessage").value;
    let resDiv = document.getElementById("aiResponse");
    if(!msg) return alert("لطفا سوال خود را بنویسید");

    resDiv.innerText = "در حال دریافت پاسخ...";
    
    let f = new FormData();
    f.append("message", msg);

    fetch("/ask_ai", {method: "POST", body: f})
    .then(r => r.json()).then(d => {
        resDiv.innerText = d.answer;
    }).catch(e => {
        resDiv.innerText = "خطا در سیستم پاسخگویی.";
    });
}