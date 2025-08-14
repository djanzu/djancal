<template>
  <div id="app">
    <div class="container">
      <div class="header">
        <h1>Django Calendar</h1>
      </div>
      
      <div class="calendar-controls">
        <button class="nav-btn" @click="previousMonth">前の月</button>
        <div class="current-month">{{ currentYear }}年{{ currentMonth }}月</div>
        <button class="nav-btn" @click="nextMonth">次の月</button>
      </div>
      
      <div class="calendar">
        <div class="calendar-header">
          <div>日</div>
          <div>月</div>
          <div>火</div>
          <div>水</div>
          <div>木</div>
          <div>金</div>
          <div>土</div>
        </div>
        
        <div class="calendar-body">
          <div v-for="day in calendarDays" 
               :key="day.date" 
               class="calendar-day"
               :class="{ 'other-month': !day.isCurrentMonth }"
               @click="openModal(day)">
            <div class="day-number">{{ day.dayNumber }}</div>
            <div v-for="event in day.events" 
                 :key="event.id" 
                 class="event"
                 :class="event.property">
              {{ event.naiyou }}
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- モーダル -->
    <div v-if="showModal" class="modal" @click="closeModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>{{ selectedDate }} の予定</h3>
          <button class="close-btn" @click="closeModal">&times;</button>
        </div>
        
        <div class="events-list" v-if="selectedDateEvents.length > 0">
          <div v-for="event in selectedDateEvents" 
               :key="event.id" 
               class="event-item"
               :class="event.property">
            <div><strong>{{ event.property === 'info' ? '情報' : 'すべきこと' }}</strong></div>
            <div>{{ event.naiyou }}</div>
            <div class="event-actions">
              <button class="btn btn-secondary" @click="editEvent(event)">編集</button>
              <button class="btn btn-danger" @click="deleteEvent(event.id)">削除</button>
            </div>
          </div>
        </div>
        
        <form @submit.prevent="addEvent">
          <div class="form-group">
            <label>内容:</label>
            <textarea v-model="newEvent.naiyou" required></textarea>
          </div>
          
          <div class="form-group">
            <label>種類:</label>
            <select v-model="newEvent.property">
              <option value="info">情報</option>
              <option value="todo">すべきこと</option>
            </select>
          </div>
          
          <button type="submit" class="btn btn-primary">追加</button>
          <button type="button" class="btn btn-secondary" @click="closeModal">キャンセル</button>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'App',
  data() {
    return {
      currentYear: new Date().getFullYear(),
      currentMonth: new Date().getMonth() + 1,
      calendarDays: [],
      showModal: false,
      selectedDate: '',
      selectedDateEvents: [],
      newEvent: {
        naiyou: '',
        property: 'info'
      },
      editingEvent: null
    }
  },
  
  mounted() {
    this.loadCalendar()
  },
  
  methods: {
    async loadCalendar() {
      try {
        const response = await axios.get(`/api/contents/monthly/?year=${this.currentYear}&month=${this.currentMonth}`)
        this.generateCalendar(response.data.calendar_data)
      } catch (error) {
        console.error('カレンダーの読み込みに失敗しました:', error)
      }
    },
    
    generateCalendar(calendarData) {
      const firstDay = new Date(this.currentYear, this.currentMonth - 1, 1)
      const lastDay = new Date(this.currentYear, this.currentMonth, 0)
      const startDate = new Date(firstDay)
      startDate.setDate(startDate.getDate() - firstDay.getDay())
      
      this.calendarDays = []
      
      for (let i = 0; i < 42; i++) {
        const currentDate = new Date(startDate)
        currentDate.setDate(startDate.getDate() + i)
        
        const dateKey = currentDate.toISOString().split('T')[0]
        const events = calendarData[dateKey] || []
        
        this.calendarDays.push({
          date: dateKey,
          dayNumber: currentDate.getDate(),
          isCurrentMonth: currentDate.getMonth() === this.currentMonth - 1,
          events: events
        })
      }
    },
    
    previousMonth() {
      if (this.currentMonth === 1) {
        this.currentYear--
        this.currentMonth = 12
      } else {
        this.currentMonth--
      }
      this.loadCalendar()
    },
    
    nextMonth() {
      if (this.currentMonth === 12) {
        this.currentYear++
        this.currentMonth = 1
      } else {
        this.currentMonth++
      }
      this.loadCalendar()
    },
    
    openModal(day) {
      this.selectedDate = day.date
      this.selectedDateEvents = day.events
      this.showModal = true
      this.newEvent = { naiyou: '', property: 'info' }
      this.editingEvent = null
    },
    
    closeModal() {
      this.showModal = false
      this.selectedDate = ''
      this.selectedDateEvents = []
      this.newEvent = { naiyou: '', property: 'info' }
      this.editingEvent = null
    },
    
    async addEvent() {
      try {
        const response = await axios.post('/api/contents/create_for_date/', {
          date: this.selectedDate,
          naiyou: this.newEvent.naiyou,
          property: this.newEvent.property
        })
        
        this.newEvent.naiyou = ''
        this.loadCalendar()
        this.selectedDateEvents = this.selectedDateEvents.concat([response.data])
      } catch (error) {
        console.error('イベントの追加に失敗しました:', error)
        alert('イベントの追加に失敗しました')
      }
    },
    
    editEvent(event) {
      this.editingEvent = event
      this.newEvent.naiyou = event.naiyou
      this.newEvent.property = event.property
    },
    
    async deleteEvent(eventId) {
      if (!confirm('このイベントを削除しますか？')) {
        return
      }
      
      try {
        await axios.delete(`/api/contents/${eventId}/`)
        this.loadCalendar()
        this.selectedDateEvents = this.selectedDateEvents.filter(e => e.id !== eventId)
      } catch (error) {
        console.error('イベントの削除に失敗しました:', error)
        alert('イベントの削除に失敗しました')
      }
    }
  }
}
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Arial', sans-serif;
  background-color: #f5f5f5;
  padding: 20px;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  overflow: hidden;
}

.header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 20px;
  text-align: center;
}

.calendar-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  background: #f8f9fa;
  border-bottom: 1px solid #dee2e6;
}

.nav-btn {
  background: #007bff;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 5px;
  cursor: pointer;
  font-size: 16px;
  transition: background 0.3s;
}

.nav-btn:hover {
  background: #0056b3;
}

.current-month {
  font-size: 24px;
  font-weight: bold;
  color: #333;
}

.calendar {
  padding: 20px;
}

.calendar-header {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 1px;
  background: #dee2e6;
  border: 1px solid #dee2e6;
}

.calendar-header > div {
  background: #f8f9fa;
  padding: 15px;
  text-align: center;
  font-weight: bold;
  color: #495057;
}

.calendar-body {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 1px;
  background: #dee2e6;
  border: 1px solid #dee2e6;
  border-top: none;
}

.calendar-day {
  background: white;
  min-height: 120px;
  padding: 10px;
  cursor: pointer;
  transition: background 0.3s;
  position: relative;
}

.calendar-day:hover {
  background: #f8f9fa;
}

.calendar-day.other-month {
  background: #f8f9fa;
  color: #adb5bd;
}

.day-number {
  font-weight: bold;
  margin-bottom: 5px;
  color: #495057;
}

.event {
  font-size: 12px;
  padding: 2px 4px;
  margin: 1px 0;
  border-radius: 3px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.event.info {
  background: #e3f2fd;
  color: #1976d2;
}

.event.todo {
  background: #fff3e0;
  color: #f57c00;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  padding: 30px;
  border-radius: 10px;
  width: 90%;
  max-width: 500px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.close-btn {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #666;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
  color: #333;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 16px;
}

.form-group textarea {
  height: 100px;
  resize: vertical;
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 16px;
  margin-right: 10px;
}

.btn-primary {
  background: #007bff;
  color: white;
}

.btn-secondary {
  background: #6c757d;
  color: white;
}

.btn-danger {
  background: #dc3545;
  color: white;
}

.events-list {
  margin-top: 10px;
}

.event-item {
  background: #f8f9fa;
  padding: 8px;
  margin: 5px 0;
  border-radius: 5px;
  border-left: 4px solid #007bff;
}

.event-item.todo {
  border-left-color: #f57c00;
}

.event-actions {
  margin-top: 5px;
}

.event-actions button {
  padding: 2px 8px;
  margin-right: 5px;
  font-size: 12px;
}
</style>
