<script setup lang="ts">
  import { useRoute } from 'vue-router'
  const route = useRoute()
</script>

<template>
  <el-container>
    <el-header>
      <h1>StarBornToolBox</h1>
    </el-header>
    <el-container>
      <el-aside width="100px">
        <el-menu router mode="vertical" :ellipsis="false" :default-active="route.path">
          <el-menu-item index="/">Home</el-menu-item>
          <el-menu-item index="/catalog">Catalog</el-menu-item>
          <el-menu-item index="/calculator">Calculator</el-menu-item>
          <el-menu-item index="/settings">Setting</el-menu-item>
        </el-menu>
      </el-aside>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>
