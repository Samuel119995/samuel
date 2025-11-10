// ----------------- Parte 1 - Aritmética -----------------
function calcularQ1() {
    const n1 = Number(document.getElementById('q1_num1').value);
    const n2 = Number(document.getElementById('q1_num2').value);
    document.getElementById('q1_result').innerText = n1 + n2;
}

function calcularQ2() {
    const n1 = Number(document.getElementById('q2_num1').value);
    const n2 = Number(document.getElementById('q2_num2').value);
    document.getElementById('q2_result').innerText = n1 - n2;
}

function calcularQ3() {
    const n1 = Number(document.getElementById('q3_num1').value);
    const n2 = Number(document.getElementById('q3_num2').value);
    document.getElementById('q3_result').innerText = n1 * n2;
}

function calcularQ4() {
    const n1 = Number(document.getElementById('q4_num1').value);
    const n2 = Number(document.getElementById('q4_num2').value);
    document.getElementById('q4_result').innerText = n2 !== 0 ? n1 / n2 : 'Erro: divisão por zero';
}

function calcularQ5() {
    const n1 = Number(document.getElementById('q5_num1').value);
    const n2 = Number(document.getElementById('q5_num2').value);
    document.getElementById('q5_result').innerText = n2 !== 0 ? Math.floor(n1 / n2) : 'Erro: divisão por zero';
}

function calcularQ6() {
    const n1 = Number(document.getElementById('q6_num1').value);
    const n2 = Number(document.getElementById('q6_num2').value);
    document.getElementById('q6_result').innerText = n2 !== 0 ? n1 % n2 : 'Erro: divisão por zero';
}

function calcularQ7() {
    const n = Number(document.getElementById('q7_num').value);
    document.getElementById('q7_result').innerText = n ** 2;
}

function calcularQ8() {
    const n = Number(document.getElementById('q8_num').value);
    document.getElementById('q8_result').innerText = n >= 0 ? Math.sqrt(n) : 'Erro: número negativo';
}

function calcularQ9() {
    const n1 = Number(document.getElementById('q9_num1').value);
    const n2 = Number(document.getElementById('q9_num2').value);
    const n3 = Number(document.getElementById('q9_num3').value);
    document.getElementById('q9_result').innerText = n1 + n2 + n3;
}

function calcularQ10() {
    const n1 = Number(document.getElementById('q10_num1').value);
    const n2 = Number(document.getElementById('q10_num2').value);
    const n3 = Number(document.getElementById('q10_num3').value);
    document.getElementById('q10_result').innerText = ((n1 + n2 + n3) / 3).toFixed(2);
}

function calcularQ11() {
    const n = Number(document.getElementById('q11_num').value);
    document.getElementById('q11_result').innerText = n * 2;
}

function calcularQ12() {
    const n = Number(document.getElementById('q12_num').value);
    document.getElementById('q12_result').innerText = n * 3;
}

function calcularQ13() {
    const n = Number(document.getElementById('q13_num').value);
    document.getElementById('q13_result').innerText = n ** 3;
}

function calcularQ14() {
    const n1 = Number(document.getElementById('q14_num1').value);
    const n2 = Number(document.getElementById('q14_num2').value);
    document.getElementById('q14_result').innerText = Math.abs(n1 - n2);
}

function calcularQ15() {
    const valor = Number(document.getElementById('q15_valor').value);
    document.getElementById('q15_result').innerText = (valor * 0.9).toFixed(2);
}

function calcularQ16() {
    const salario = Number(document.getElementById('q16_salario').value);
    document.getElementById('q16_result').innerText = (salario * 1.15).toFixed(2);
}

function calcularQ17() {
    const idade = Number(document.getElementById('q17_idade').value);
    document.getElementById('q17_result').innerText = idade * 12;
}

function calcularQ18() {
    const idade = Number(document.getElementById('q18_idade').value);
    document.getElementById('q18_result').innerText = idade * 365;
}

function calcularQ19() {
    const n = Number(document.getElementById('q19_num').value);
    document.getElementById('q19_result').innerText = `Antecessor: ${n-1}, Sucessor: ${n+1}`;
}

function calcularQ20() {
    const n1 = Number(document.getElementById('q20_num1').value);
    const n2 = Number(document.getElementById('q20_num2').value);
    document.getElementById('q20_result').innerText = n1 > n2 ? n1 : n2;
}

// ----------------- Parte 2 - Lógica -----------------

function calcularQ21() {
    const idade = Number(document.getElementById('q21_idade').value);
    document.getElementById('q21_result').innerText = idade >= 18 ? "Maior de idade" : "Menor de idade";
}

function calcularQ22() {
    const n1 = Number(document.getElementById('q22_num1').value);
    const n2 = Number(document.getElementById('q22_num2').value);
    document.getElementById('q22_result').innerText = n1 > n2 ;
}

function calcularQ23() {
    const n = Number(document.getElementById('q23_num').value);
    document.getElementById('q23_result').innerText = n > 0 ? "Número positivo" : "Número negativo ou zero";
}

function calcularQ24() {
    const n = Number(document.getElementById('q24_num').value);
    document.getElementById('q24_result').innerText = n % 2 === 0 ? "Número par" : "Número ímpar";
}

function calcularQ25() {
    const n1 = Number(document.getElementById('q25_num1').value);
    const n2 = Number(document.getElementById('q25_num2').value);
    document.getElementById('q25_result').innerText = n1 % 2 === 0 && n2 % 2 === 0 ? "Os dois números são pares" : "Pelo menos um número é ímpar";
}

function calcularQ26() {
    const n1 = Number(document.getElementById('q26_num1').value);
    const n2 = Number(document.getElementById('q26_num2').value);
    document.getElementById('q26_result').innerText = n1 % 2 === 0 || n2 % 2 === 0 ? "Pelo menos um número é par" : "Nenhum número é par (ambos ímpares)";
}

function calcularQ27() {
    const n1 = Number(document.getElementById('q27_num1').value);
    const n2 = Number(document.getElementById('q27_num2').value);
    document.getElementById('q27_result').innerText = n1 % 2 !== 0 && n2 % 2 !== 0 ? "Os dois números são ímpares" : "Pelo menos um número é par";
}

function calcularQ28() {
    const idade = Number(document.getElementById('q28_idade').value);
    document.getElementById('q28_result').innerText = idade >= 18 ? "Maior de idade" : "Menor de idade";
}

function calcularQ29() {
    const nota = Number(document.getElementById('q29_nota').value);
    document.getElementById('q29_result').innerText = nota >= 6 ? "Aprovado" : "Reprovado";
}

function calcularQ30() {
    const n1 = Number(document.getElementById('q30_nota1').value);
    const n2 = Number(document.getElementById('q30_nota2').value);
    const media = (n1 + n2) / 2;
    document.getElementById('q30_result').innerText = media >= 6 ? `Aprovado com média ${media.toFixed(1)}` : `Reprovado com média ${media.toFixed(1)}`;
}

function calcularQ31() {
    const n1 = Number(document.getElementById('q31_num1').value);
    const n2 = Number(document.getElementById('q31_num2').value);
    const maior = n1 > n2 ? n1 : n2;
    document.getElementById('q31_result').innerText = maior > 10 ? `O maior número (${maior}) é maior que 10` : `O maior número (${maior}) não é maior que 10`;
}

// ----------------- Parte 2 - Lógica -----------------

function calcularQ32() {
    const n1 = Number(document.getElementById('q32_num1').value);
    const n2 = Number(document.getElementById('q32_num2').value);
    const n3 = Number(document.getElementById('q32_num3').value);
    document.getElementById('q32_result').innerText = n1 > 0 && n2 > 0 && n3 > 0 ? "Todos são positivos" : "Pelo menos um número não é positivo";
}

function calcularQ33() {
    const n = Number(document.getElementById('q33_num').value);
    document.getElementById('q33_result').innerText = n >= 10 && n <= 50 ? "Está entre 10 e 50" : "Não está entre 10 e 50";
}

function calcularQ34() {
    const n = Number(document.getElementById('q34_num').value);
    document.getElementById('q34_result').innerText = n < 100 || n > 200 ? "Não está entre 100 e 200" : "Está entre 100 e 200";
}

function calcularQ35() {
    const idade = Number(document.getElementById('q35_idade').value);
    document.getElementById('q35_result').innerText = idade >= 18 && idade <= 30 ? "Idade entre 18 e 30 anos" : "Fora da faixa de 18 a 30 anos";
}

// ----------------- Parte 3 - Aritmética + Lógica -----------------

function calcularQ36() {
    const n1 = Number(document.getElementById('q36_num1').value);
    const n2 = Number(document.getElementById('q36_num2').value);
    document.getElementById('q36_result').innerText = n1 + n2 > 100 ? "Soma maior que 100" : "Soma menor ou igual a 100";
}

function calcularQ37() {
    const n1 = Number(document.getElementById('q37_num1').value);
    const n2 = Number(document.getElementById('q37_num2').value);
    const n3 = Number(document.getElementById('q37_num3').value);
    const media = (n1 + n2 + n3) / 3;
    document.getElementById('q37_result').innerText = media > 7 ? `Média ${media.toFixed(1)} > 7` : `Média ${media.toFixed(1)} ≤ 7`;
}

function calcularQ38() {
    const n1 = Number(document.getElementById('q38_num1').value);
    const n2 = Number(document.getElementById('q38_num2').value);
    document.getElementById('q38_result').innerText = n2 !== 0 && n1 % n2 === 0 ? "Resto é zero" : "Resto diferente de zero";
}

function calcularQ39() {
    const n1 = Number(document.getElementById('q39_num1').value);
    const n2 = Number(document.getElementById('q39_num2').value);
    const produto = n1 * n2;
    document.getElementById('q39_result').innerText = produto > 50 && produto < 100 ? "Produto entre 50 e 100" : "Fora da faixa (≤50 ou ≥100)";
}

function calcularQ40() {
    const n = Number(document.getElementById('q40_num').value);
    document.getElementById('q40_result').innerText = n > 0 && n % 2 === 0 ? "Positivo e par" : "Não é positivo e par";
}

function calcularQ41() {
    const n = Number(document.getElementById('q41_num').value);
    document.getElementById('q41_result').innerText = n % 5 === 0 ? "Múltiplo de 5" : "Não é múltiplo de 5";
}

function calcularQ42() {
    const n = Number(document.getElementById('q42_num').value);
    document.getElementById('q42_result').innerText = n % 3 === 0 && n % 5 === 0 ? "Múltiplo de 3 e 5" : "Não é múltiplo de 3 e 5";
}

function calcularQ43() {
    const n = Number(document.getElementById('q43_num').value);
    document.getElementById('q43_result').innerText = n > 0 ? "Positivo" : n < 0 ? "Negativo" : "Zero";
}

function calcularQ44() {
    const n = Number(document.getElementById('q44_num').value);
    document.getElementById('q44_result').innerText = (n >= 1 && n <= 10) || (n >= 20 && n <= 30) ? "Está dentro de uma das faixas" : "Fora das faixas";
}

function calcularQ45() {
    const n = Number(document.getElementById('q45_num').value);
    document.getElementById('q45_result').innerText = n % 2 !== 0 && n > 50 ? "Ímpar e maior que 50" : "Não atende à condição";
}

function calcularQ46() {
    const n1 = Number(document.getElementById('q46_num1').value);
    const n2 = Number(document.getElementById('q46_num2').value);
    document.getElementById('q46_result').innerText = Math.abs(n1 - n2) > 10 ? "Diferença maior que 10" : "Diferença menor ou igual a 10";
}

function calcularQ47() {
    const n1 = Number(document.getElementById('q47_num1').value);
    const n2 = Number(document.getElementById('q47_num2').value);
    const n3 = Number(document.getElementById('q47_num3').value);
    document.getElementById('q47_result').innerText = n1 * n2 * n3 > 0 ? "Produto positivo" : "Produto não positivo";
}

function calcularQ48() {
    const n = Number(document.getElementById('q48_num').value);
    document.getElementById('q48_result').innerText = n % 2 === 0 || n % 7 === 0 ? "Múltiplo de 2 ou 7" : "Não é múltiplo de 2 nem de 7";
}

function calcularQ49() {
    const n = Number(document.getElementById('q49_num').value);
    document.getElementById('q49_result').innerText = n > 100 || n < 50 ? "Maior que 100 ou menor que 50" : "Entre 50 e 100";
}

function calcularQ50() {
    const n1 = Number(document.getElementById('q50_num1').value);
    const n2 = Number(document.getElementById('q50_num2').value);
    const n3 = Number(document.getElementById('q50_num3').value);
    document.getElementById('q50_result').innerText = n1 > 0 && n2 > 0 && n3 > 0 ? "Todos positivos" : "Pelo menos um não é positivo";
}
