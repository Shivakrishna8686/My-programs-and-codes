Name = 'Shiva';
Tstudents = 3;
Tchocolates = 10;
CperS = Tchocolates / Tstudents; // or Math.floor(Tchocolates / Tstudents);  i got the Math.floor() method from google
RemChoco = Tchocolates % Tstudents;
console.log(`Hey ${Name}, total chocolates are ${Tchocolates}, students are ${Tstudents}, each student gets ${CperS}, remaining chocolates are ${RemChoco}`)