<script setup lang="ts">

</script> 

<template>
    <main>
        <div class="page">
            <div class="frame-1"> 
                <span style="color:#795b43">ДнД это настольная игра для всех полов и возрастов.</span>
                В ней ты погружаешься в фантастический мир, созданный мастером.
                Он может быть каким угодно. От настоящего средневековья с драконами и подземелья, 
                до футуристического мира будущего с роботами и космическими кораблями. 
            </div>
            <div class="frame-2">
                <span style="color:#795b43"> Для игры ты создаешь своего персонажа с помощью игрового справочника. Но это не значит, что из-за этого нет места для фантазии.</span> 
                С помощью книги игрока ты создаешь основу персонажа: его расу, класс, способности. 
                А вот его история, черты характера, слабости и привязанности целиком зависят от игрока.
            </div>
            <div class="frame-3">
                <span style="color:#795b43">Персонаж может ярким и разговорчивым, может быть задумчивым и угрюмым.</span>
                От этого зависит его дальнейший отыгрыш.
                Ты погружаешься в созданного героя, думаешь как бы он поступил в той или иной ситуации,
                чтобы сказал и как бы повел себя.
            </div>
            <div class="frame-4">
                <span style="color:#795b43">Игрок становится кем-то вроде актёра, играющего созданную им личность.</span>
                В свою очередь мастер направляет игроков,
                дает сюжет и сторонних персонажей. Он как рулевой, говорящий что можно сделать.
                Однако мир ДнД открыт и ты можешь делать любые вещи в рамках сюжета.
            </div>
            <div class="frame-img-1">    
                <img class="scetch" src="/assets/img/about1.png">
            </div>
            <div class="frame-img-2">    
                <img class="scetch" src="/assets/img/about2.png">
            </div>
            <div class="frame-img-3">    
                <img class="scetch" src="/assets/img/about3.png">
            </div>
            <div class="frame-img-4">    
                <img class="scetch" src="/assets/img/about4.png">
            </div>
            <div class="box-parr">
                Так что же ДнД в общих чертах? Огромный мир, полный приключений. Рядом с тобой друзья - твоя команда в этом приключении. А так же мастер - создатель этого мира. Решай загадки, дерись с врагами, зарабатывай сокровища. <br>
                Добро пожаловать в мир ДнД!
            </div>
            <img class="backsvg" src="/assets/AboutDnDbackground.svg">
        </div>
    </main>
</template>

<style scoped>

.page{
    margin: 20px 150px;
}

.scetch{
    position: relative;
    max-width: 450px;
    border-radius: 40px;
    z-index: 1;
}

.box-parr{
    position: absolute;
    top: 186%;
    left: 16%;
    max-width: 70%;
    border-radius: 30px;
    background-color:rgba(73,56,43,0.5) ;
    padding: 2%;

    text-align: center;
    font-size: 1.6rem;
    color: var(--color-eggshell);
}

.frame-1, .frame-2, .frame-3, .frame-4{
    position: absolute;
    border-radius: 50px;
    padding: 1.5%;
    background-color: rgba(240,234,210,0.8);
    z-index: 2;

    font-size: 1.5rem;
    line-height: 1.9rem;
    font-weight: 300;
    text-align: justify;
    color: #000000;
}

.frame-img-1, .frame-img-2, .frame-img-3, .frame-img-4{
    position: absolute;
    padding: 0.9%;
    border-radius: 50px;
    background-color: rgba(240,234,210,0.8);
}

.frame-1{
    max-width: 52%;
    top: 18%;
    left: 3%;
}

.frame-2{
    max-width: 56%;
    top: 75%;
    left: 40%;
}

.frame-3{
    max-width: 55%;
    top: 104%;
    left: 3%;
}

.frame-4{
    max-width: 50%;
    top: 152%;
    left: 42%;
}

.frame-img-1{
    max-width: 58%;
    max-height: 90%;
    top: 10%;
    left: 60%;
}

.frame-img-2{
    max-width: 65%;
    top: 47%;
    left: 5%;
}

.frame-img-3{
    max-width: 60%;
    top: 104%;
    left: 60%;
}

.frame-img-4{
    max-width: 60%;
    top: 130%;
    left: 6%;
}

.backsvg{
    position: absolute;
    max-width: 200%;
    max-height: 200%;
    left: 0%;
    top: 0%;
    z-index: 0;
}


main{
background-color: #d6b38a;
width: auto;
height: 210vh;
}

</style>
