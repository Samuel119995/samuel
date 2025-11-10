// 1
function q1() {
    let res = [];
    for (let i = 1; i <= 10; i++) res.push(i);
    r1.textContent = res.join(", ");
  }
  
  // 2
  function q2() {
    let res = [];
    let i = 10;
    while (i >= 1) {
      res.push(i);
      i--;
    }
    r2.textContent = res.join(", ");
  }
  
  // 3
  function q3() {
    let res = [];
    for (let i = 2; i <= 20; i += 2) res.push(i);
    r3.textContent = res.join(", ");
  }
  
  // 4
  function q4() {
    let res = [];
    for (let i = 1; i <= 30; i += 2) res.push(i);
    r4.textContent = res.join(", ");
  }
  
  // 5
  function q5() {
    const n = Number(n5.value);
    let soma = 0;
    for (let i = 1; i <= n; i++) soma += i;
    r5.textContent = `Soma = ${soma}`;
  }
  
  // 6
  function q6() {
    let res = [];
    for (let i = 3; i <= 50; i += 3) res.push(i);
    r6.textContent = res.join(", ");
  }
  
  // 7
  function q7() {
    let soma = 0, n;
    do {
      n = Number(prompt("Digite um número (0 para sair):"));
      soma += n;
    } while (n !== 0);
    r7.textContent = `Soma total = ${soma}`;
  }
  
  // 8
  function q8() {
    const n = Number(n8.value);
    let res = "";
    for (let i = 1; i <= 10; i++) res += `${n} x ${i} = ${n * i}\n`;
    r8.textContent = res;
  }
  
  // 9
  function q9() {
    let res = "";
    for (let i = 1; i <= 5; i++) {
      let n = Number(prompt(`Digite o ${i}º número:`));
      res += `${n} é ${n % 2 == 0 ? "par" : "ímpar"}\n`;
    }
    r9.textContent = res;
  }
  
  // 10
  function q10() {
    let n, count = 0;
    do {
      n = Number(prompt("Digite um número (negativo para parar):"));
      if (n > 0) count++;
    } while (n >= 0);
    r10.textContent = `${count} números positivos.`;
  }
  
  // 11
  function q11() {
    let sp = 0, si = 0;
    for (let i = 1; i <= 10; i++) {
      let n = Number(prompt(`Digite o ${i}º número:`));
      if (n % 2 == 0) sp += n;
      else si += n;
    }
    r11.textContent = `Soma pares = ${sp}\nSoma ímpares = ${si}`;
  }
  
  // 12
  function q12() {
    let n = Number(prompt("1º número:")), maior = n, menor = n;
    for (let i = 2; i <= 5; i++) {
      n = Number(prompt(`${i}º número:`));
      if (n > maior) maior = n;
      if (n < menor) menor = n;
    }
    r12.textContent = `Maior=${maior}, Menor=${menor}`;
  }
  
  // 13
  function q13() {
    let soma = 0;
    for (let i = 1; i <= 5; i++) soma += Number(prompt(`Nota ${i}:`));
    let media = soma / 5;
    r13.textContent = `Média=${media.toFixed(2)} → ${media >= 7 ? "Aprovado" : "Reprovado"}`;
  }
  
  // 14
  function q14() {
    let c = 0;
    for (let i = 1; i <= 100; i++) if (i % 4 == 0) c++;
    r14.textContent = `${c} múltiplos de 4.`;
  }
  
  // 15
  function q15() {
    const n = Number(n15.value);
    if (n <= 1) return r15.textContent = "Não é primo";
    let primo = true;
    for (let i = 2; i < n; i++) if (n % i == 0) primo = false;
    r15.textContent = `${n} ${primo ?"é" : "não é"} primo.`;
  }
  
  // 16
  function q16() {
    const senhaCorreta = "1234";
    let tent = 0, senha;
    do {
      senha = prompt("Digite a senha:");
      tent++;
      if (senha === senhaCorreta) return r16.textContent = "Acesso permitido!";
    } while (tent < 3);
    r16.textContent = "Bloqueado após 3 tentativas.";
  }
  
  // 17
  function q17() {
    let res = "";
    for (let i = 1; i <= 10; i++) res += `${i}² = ${i * i}\n`;
    r17.textContent = res;
  }
  
  // 18
  function q18() {
    const p = n18.value.toLowerCase();
    let c = 0;
    for (let l of p) if ("aeiou".includes(l)) c++;
    r18.textContent = `"${p}" tem ${c} vogais.`;
  }
  
  // 19
  function q19() {
    let c = 0;
    for (let i = 1; i <= 10; i++) {
      let n = Number(prompt(`Número ${i}:`));
      if (n >= 10 && n <= 50) c++;
    }
    r19.textContent = `${c} estão entre 10 e 50.`;
  }
  
  // 20
  function q20() {
    const n = Number(n20.value), m = Number(m20.value);
    let res = "";
    for (let i = 1; i <= m; i++) res += `${n} x ${i} = ${n * i}\n`;
    r20.textContent = res;
  }
  