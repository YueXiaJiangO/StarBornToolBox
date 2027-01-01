<script setup lang="ts">
</script>

<template>
  <el-container style="padding: 24px; display: flex;">
    <el-header>
      <h1>StarBornToolBox</h1>
    </el-header>
    <el-container>
      <el-asider>
        <el-menu router mode="vertical" :ellipsis="false">
          <el-menu-item index="/">Home</el-menu-item>
          <el-menu-item index="/catalog">Catalog</el-menu-item>
          <el-menu-item index="/calculator">Calculator</el-menu-item>
          <el-menu-item index="/setting">Setting</el-menu-item>
        </el-menu>
      </el-asider>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>
