<script>
/*                        */
/*Не работает!! в процессе*/
/*                        */
export default {
  data() {
    return {
      currentIndex: 0,
      items: [
        { image: "/assets/img/image2.png", alt: 'Image 1' },
        { image: '/assets/img/IMG_0112 1.png', alt: 'Image 2' },
        { image: '/assets/img/IMG_0115 1 (1).png', alt: 'Image 3' },
      ],
    };
  },
  computed: {
  carouselStyle() {
    return {
      transition: 'transform 0.5s ease',
    };
  },
},

  methods: {
    next() {
      this.currentIndex = (this.currentIndex + 1) % this.items.length;
    },
    prev() {
      this.currentIndex = (this.currentIndex - 1 + this.items.length) % this.items.length;
    },
    goToSlide(index) {
      this.currentIndex = index;
    },
  },
};
</script>

<template>
  <div class="carousel">
    <div class="carousel-inner" :style="carouselStyle">
      <div class="carousel-item" v-for="(item, index) in items" :key="index" v-show="currentIndex === index">
        <img :src="item.image" :alt="item.alt" />
      </div>
    </div>
    <button @click="prev" class="carousel-control prev">❮</button>
    <button @click="next" class="carousel-control next">❯</button>
    <div class="carousel-indicators">
      <span v-for="(item, index) in items" :key="index" @click="goToSlide(index)" class="indicator" :class="{ active: currentIndex === index }"></span>
    </div>
  </div>
</template>


<style>
.carousel {
  position: relative;
  overflow: hidden;
  width: 100%;
  max-width: 600px; /* Adjust as needed */
  margin: auto;
}

.carousel-inner {
  display: flex;
}

.carousel-item {
  min-width: 100%;
}

.carousel img {
  width: 100%;
  border-radius: 10px; /* Optional styling */
}

.carousel-control {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background-color: rgba(255, 255, 255, 0.7);
  border: none;
  cursor: pointer;
  padding: 10px;
}

.prev {
  left: 10px;
}

.next {
  right: 10px;
}

.carousel-indicators {
  text-align: center;
  margin-top: 10px;
}

.indicator {
  display: inline-block;
  width: 10px;
  height: 10px;
  margin: 0 5px;
  border-radius: 50%;
  background-color: lightgray;
  cursor: pointer;
}

.indicator.active {
  background-color: gray;
}
</style>