<script>
  import { ref } from 'vue';

  //data
  const HealthUrl = ref("http://127.0.0.1:8765/api/health")
</script>

<template>
  <main>
    <h1>Hello world!</h1>
    <a :href="HealthUrl" target="_blank">
      <button>Health Check</button>
    </a>
  </main>
</template>
