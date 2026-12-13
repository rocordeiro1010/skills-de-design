---
name: principios-de-movimento
description: Vinte princípios de animação e de UX para aplicar ao criar ou revisar qualquer animação — vídeo em Remotion ou HyperFrames, texto animado, motion graphics, slides animados ou interface. Use antes de animar e de novo antes de renderizar a versão final.
---

# Princípios de movimento

Lista de conferência para animação. Escrita com palavras próprias a partir
dos doze princípios clássicos de animação e de leis conhecidas de UX.

Como usar: antes de animar, escolha os princípios que a cena pede. Antes de
renderizar, passe pela lista e corrija o que falhar. Não é para aplicar todos
em toda cena.

## Animação

1. **Esmagar e esticar.** O que bate ou cai deforma um pouco no impacto
   (escala em um eixo sobe, no outro desce). Dá peso.
2. **Antecipação.** Antes de um movimento grande, um pequeno movimento no
   sentido contrário (recuo de 3 a 6 quadros).
3. **Foco da cena.** Um ponto de atenção por vez. Se dois elementos entram
   juntos, um deles é secundário (menor, mais apagado ou atrasado).
4. **Pose a pose.** Defina primeiro os quadros-chave (início, impacto, fim)
   e só depois o movimento entre eles.
5. **Continuação.** Quando o elemento principal para, as partes dele terminam
   alguns quadros depois (texto assenta depois do cartão, sombra depois do
   objeto).
6. **Aceleração e desaceleração.** Nunca velocidade constante. Entradas
   desaceleram no fim; saídas aceleram no começo. Use mola ou curva, não
   movimento linear.
7. **Arcos.** Trajetos longos fazem uma leve curva, não uma reta.
8. **Ação secundária.** Um detalhe pequeno reforça o movimento principal
   (brilho, risco, partícula), sem competir com ele.
9. **Tempo.** A duração define a sensação. Entrada de texto ou elemento:
   6 a 10 quadros a 30 fps (até uns 300 ms). Mais que isso parece lento.
10. **Exagero.** Passe um pouco do real no momento-chave (escala 1,1 a 1,5 e
    volta) para o impacto ser sentido.
11. **Volume.** Dê profundidade ao que é plano: sombra, perspectiva leve,
    camadas que se movem em velocidades diferentes.
12. **Apelo.** O conjunto tem que ser agradável de olhar: poucas cores,
    hierarquia clara, espaço para respirar.

## UX (valem para texto na tela, botões e chamadas para ação)

13. **Lei de Fitts.** O que deve ser clicado ou lido primeiro é grande e fica
    perto de onde o olho já está.
14. **Alvos generosos.** Botão e chamada para ação nunca pequenos; em vídeo
    vertical, o texto principal ocupa boa parte da largura.
15. **Lei de Hick.** Quanto mais opções na tela, mais lenta a decisão. Uma
    ideia por tela; uma chamada para ação por vídeo.
16. **Lei de Miller.** Listas na tela com no máximo cinco itens; acima disso,
    divida em grupos ou em mais de uma cena.
17. **Limiar de Doherty.** Resposta a uma ação em até 400 ms. Em vídeo: a
    imagem reage à palavra falada sem atraso perceptível.
18. **Lei de Postel.** Tolere a entrada, seja rigoroso na saída: o texto na
    tela tem que ler bem mesmo sem som, e o som tem que fazer sentido mesmo
    sem olhar.
19. **Lei de Jakob.** As pessoas esperam o padrão que já conhecem. Respeite
    as áreas seguras e os costumes da plataforma (legenda embaixo, gancho nos
    primeiros 2 segundos).
20. **Frequência de uso.** O que aparece mais vezes merece mais cuidado: a
    transição padrão e a entrada de texto são mais importantes que o efeito
    especial de uma cena.

## Conferência antes de renderizar

- Algum elemento se move em velocidade constante? (6)
- Alguma entrada dura mais de 10 quadros sem motivo? (9)
- Há dois focos disputando a atenção na mesma tela? (3, 15)
- O momento mais importante do vídeo tem exagero e ação secundária? (8, 10)
- Alguma lista tem mais de cinco itens? (16)
- A imagem acompanha a narração palavra a palavra? (17)
