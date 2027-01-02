<script setup lang="ts">
  import { ref, computed } from 'vue'
  import { dishes } from '../stores/dishes'

  // 当前选中的菜 id 与份数；qty 被清空时 el-input-number 会给 null，下面统一用 ?? 0 兜住
  const selectedId = ref(dishes[0].id)
  const qty = ref<number | null>(1)
  const isBoosted = ref(false)

  const selectedDish = computed(() => dishes.find(dish => dish.id === selectedId.value))
  // 表格行：配方每项 × 份数，顺带算出小计
  const lines = computed(() => (selectedDish.value?.recipe ?? []).map(recipeItem => ({
    ...recipeItem,
    total: recipeItem.qty * (qty.value ?? 0),
    subtotal: recipeItem.qty * (qty.value ?? 0) * recipeItem.unitPrice,
  })))
  const directValue = computed(() => lines.value.reduce((sum, line) => sum + line.subtotal, 0))
  const dishValue = computed(() => (selectedDish.value?.sellPrice ?? 0) * (qty.value ?? 0))
  const boostedDishValue = computed(() => Math.round(dishValue.value * (isBoosted.value ? 1.35 : 1)))
  const delta = computed(() => boostedDishValue.value - directValue.value)
</script>

<template>
  <el-container>
    <el-main>
      <el-card>
        <div class="form-row">
          <el-select v-model="selectedId" placeholder="选择料理" style="width: 220px">
            <el-option v-for="dish in dishes" :key="dish.id" :label="dish.name" :value="dish.id" />
          </el-select>
          <el-input-number v-model="qty" :min="1" :max="999" />
          <el-switch v-model="isBoosted" active-text="当日涨价 x1.35" />
        </div>

        <el-table :data="lines">
          <el-table-column prop="name" label="原料" />
          <el-table-column prop="unitPrice" label="单价" />
          <el-table-column prop="qty" label="单份用量" />
          <el-table-column prop="total" label="总用量" />
          <el-table-column prop="subtotal" label="小计" />
        </el-table>

        <div class="result">
          <span>直接卖原料：{{ directValue }}</span>
          <span>成品价值：{{ boostedDishValue }}</span>
          <span :class="delta >= 0 ? 'gain' : 'loss'">差值：{{ delta }}</span>
        </div>
        <p class="note">单价按加工品售价；成品按 5★ 原价 5600，未计 35% 涨价</p>
      </el-card>
    </el-main>
  </el-container>
</template>

<style scoped>
  .form-row {
    display: flex;
    gap: 12px;
    margin-bottom: 12px;
  }
  .result {
    display: flex;
    gap: 24px;
    margin-top: 12px;
    font-weight: bold;
  }
  .gain { color: #3a7d44; }
  .loss { color: #c0392b; }
  .note {
    margin: 8px 0 0;
    font-size: 12px;
    color: var(--text);
  }
</style>
