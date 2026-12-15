<script setup lang="ts">

</script> 

<template>
    <main>
        <div class="page">
            <div class="xz-parr">
                <p class="xz"> <span style="color:#795b43">Наш проект создан для помощи игрокам.</span> 
                Можно создать уникального персонажа,
                 с интересным характером, неординарной расой и классом. Но встает вопрос того как он выглядит. 
                Поиск идеального визуального образа может превратиться в настоящую головоломку.
                 Вы можете потратить часы на изучение множества изображений в интернете, 
                 но так и не найти то, что вам нужно. То цвет глаз не совпадает с вашим замыслом,
                  то одежда не подходит по стилю, а в некоторых случаях всё вроде бы идеально, 
                  но раса не соответствует вашему выбору.<br> </p>
                <img class="scetch" src="/assets/img/image 4.png">
                <img class="scetch" src="/assets/img/image 6.png">
            </div>
            <div class="xz2-parr">
                <img src="/assets/img/image 8.png">
                <p class="xz2">Именно для решения этой проблемы и был разработан наш редактор. 
                    Он предоставляет вам возможность <span style="color:#795b43">подобрать идеальную внешность для вашего персонажа, 
                    создавая его именно таким, каким вы его себе представляете. </span>
                    Наши замечательные иллюстраторы учли самые разные предпочтения пользователей.
                     Мы предлагаем широкий спектр стилей — от простых и лаконичных образов до сложных и замысловатых.
                     Можно скомпоновать облик до самых мельчайших деталей,
                    что делает наш редактор незаменимым для игроков.
                     Мы уверены, что с нашим редактором процесс создания вашего героя станет увлекательным и вдохновляющим!<br></p>
            </div>
        </div>
    </main>
</template>

<style scoped>
.page{
    margin: 20px 150px;
}



img{
    margin: 25px;
    max-width: 400px
}

.scetch{
    max-width: 200px
}

.xz-parr{
    display:flex;
    flex-direction: row;
    align-items: center;
}

.xz2-parr{
    display:flex;
    flex-direction: row;
    align-items: center;
}

main{
background-color: #f2ddc6;
width: auto;
height: auto;
}

.xz{
    position: flex;
    margin: 25px;
    width: 50%;
    height: auto;
    
font-size: 18px;
line-height: 22px;
font-family: 'Kreadon';
font-style: normal;
font-weight: 300;
text-align: justify;

color: #000000;
}

.xz2{
    position: flex;
    margin: 40px;

    width: 50%;
    height: auto;

font-family: 'Kreadon';
font-style: normal;
font-weight: 300;
font-size: 18px;
line-height: 22px;
text-align: justify;

color: #000000;
}
</style>
