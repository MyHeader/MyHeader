const botao = document.querySelector('#btn');
const parag = document.querySelector('#parag');
const file = document.querySelector('#file');

botao.addEventListener('click', ()=>{
    parag.textContent = "Foi clicado !";
})

file.addEventListener('change', async function(){
    const arquivo = this.files[0];
    if (!arquivo) return;

    const formData = new FormData();
    formData.append("file", arquivo);

    try {
        const response = await fetch("/upload", {
            method: "POST",
            body: formData,
        });

        const result = await response.json();
        if (response.ok) {
            parag.textContent = `Recebido: ${result.nome}`;
            console.log("Recebido", result);
            if (result.metadados) {
                console.log("Metadados", result.metadados);
            }
            if (result.aviso) {
                console.warn(result.aviso);
            }
        } else {
            parag.textContent = "Não recebido";
            console.log("Não recebido", result);
        }
    } catch (erro) {
        parag.textContent = "Erro ao enviar";
        console.error(erro);
    }
});
