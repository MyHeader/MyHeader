const botao = document.querySelector('#btn');
const parag = document.querySelector('#parag');
const file = document.querySelector('#file');

botao.addEventListener('click', ()=>{
    parag.textContent = "Foi clicado !";
})

file.addEventListener('change', function(){
    const arquivo = this.files[0];
    const leitor = new FileReader();

});

async function sentData() {
    const url = "http://127.0.0.1:50
}