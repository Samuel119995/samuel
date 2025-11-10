var btnSomar = document.getElementById("btnSomar");
var btnSubitrair = document.getElementById("btnSubitrair");
var btnMultiplicar = document.getElementById("btnMultiplicar");
var btnDividir = document.getElementById("btnDividir");


btnSomar.addEventListener("click",function(){
    
    var value1 = document.getElementById("value1").value;

    var value2 = document.getElementById("value2").value;

    var sum = parseInt(value1) + parseInt(value2);

    document.getElementById("result").innerHTML = sum;
})

btnSubitrair.addEventListener("click",function(){
    
    var value1 = document.getElementById("value1").value;

    var value2 = document.getElementById("value2").value;

    var sum = parseInt(value1) - parseInt(value2);

    document.getElementById("result").innerHTML = subi;
})

btnMultiplicar.addEventListener("click",function(){
    
    var value1 = document.getElementById("value1").value;

    var value2 = document.getElementById("value2").value;

    var sum = parseInt(value1) * parseInt(value2);

    document.getElementById("result").innerHTML = mult;
})

btnDividir.addEventListener("click",function(){
    
    var value1 = document.getElementById("value1").value;

    var value2 = document.getElementById("value2").value;

    var sum = parseInt(value1) / parseInt(value2);

    document.getElementById("result").innerHTML = div.tofixed(2);
    
})



btncalcular.addEventListener("click", function(){
    var nota1 = document.getElementById("nota").value
    var nota2 = document.getElementById("nota2").value

    var media = 
})

