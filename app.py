import streamlit as st
from streamlit.components.v1 import html
import pandas as pd
import random
import time
import math

# 页面配置
st.set_page_config(
    page_title="🤔 今天吃什么？",
    page_icon="🍽️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 自定义CSS样式 - 统一所有按钮样式
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #e6d9f2, #c8b7e4, #a095d0, #7a6bc8);
        min-height: 100vh;
        width: 100vw;
        position: fixed;
        top: 0;
        left: 0;
        z-index: -1;
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    
    /* 添加莫奈风格的纹理效果 */
    .stApp::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-size: 200% 200%;
        opacity: 0.1;
        z-index: -2;
        animation: moveTexture 10s linear infinite;
    }
    
    @keyframes moveTexture {
        0% { transform: translate(0, 0); }
        100% { transform: translate(-50%, -50%); }
    }
    
    /* 添加水彩笔触效果 */
    .stApp::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle at center, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0) 70%);
        z-index: -1;
        opacity: 0.3;
    }
    
    /* 主容器 - 中心对齐，保持内容可读性 */
    .main-container {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        padding: 2rem;
        margin: 1rem;
        backdrop-filter: blur(10px);
        width: 100%;
        max-width: 600px;
        height: 100%;
        max-height: 80vh;
        overflow-y: auto;
    }
    
    /* 首页容器 */
    .hero-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 60vh;
        padding: 2rem;
        text-align: center;
        background: transparent;
        border-radius: 20px;
        margin: 1rem;
        position: relative;
        overflow: hidden;
        color: white;
    }
    
    .hero-container::before {
        content: "";
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0) 70%);
        transform: rotate(30deg);
    }
    
    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: white;
        margin-bottom: 1rem;
        text-shadow: 0 2px 10px rgba(0,0,0,0.2);
        position: relative;
        z-index: 2;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        color: rgba(255,255,255,0.9);
        margin-bottom: 2rem;
        max-width: 80%;
        line-height: 1.6;
        position: relative;
        z-index: 2;
    }
    
    /* 决策按钮 - 首页大按钮 */
    .decision-btn-hero {
        position: relative;
        z-index: 2;
        padding: 1.2rem 2.5rem;
        font-size: 1.3rem;
        font-weight: 600;
        background: white;
        color: #654ea3;
        border: none;
        border-radius: 50px;
        cursor: pointer;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
    }
    
    .decision-btn-hero:hover {
        transform: translateY(-3px) scale(1.03);
        box-shadow: 0 15px 30px rgba(0,0,0,0.25);
    }
    
    .decision-btn-hero:active {
        transform: translateY(1px);
    }
    
    .decision-btn-hero::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
        transform: translateX(-100%);
        transition: transform 0.6s ease;
    }
    
    .decision-btn-hero:hover::after {
        transform: translateX(100%);
    }
    
    .food-illustration {
        width: 200px;
        height: 200px;
        margin-bottom: 2rem;
        position: relative;
        z-index: 2;
    }
    
    .floating-element {
        position: absolute;
        border-radius: 50%;
        background: rgba(255,255,255,0.1);
        animation: float 6s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0) translateX(0); }
        25% { transform: translateY(-20px) translateX(10px); }
        50% { transform: translateY(-10px) translateX(20px); }
        75% { transform: translateY(-30px) translateX(-10px); }
    }
    
    /* 结果页样式 */
    .result-container {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        padding: 2rem;
        margin: 1rem;
        backdrop-filter: blur(10px);
    }
    
    .final-dish {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        animation: pulse 2s infinite;
        color: #654ea3;
        margin: 2rem 0;
    }
    
    .continue-hint {
        text-align: center;
        color: #888;
        margin-top: 3rem;
        animation: fadeIn 2s infinite alternate;
    }
    
    /* 游戏选择页样式 */
    .games-container {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        padding: 2rem;
        margin: 1rem;
        backdrop-filter: blur(10px);
    }
    
    .game-card-transparent {
        background: transparent;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
        cursor: pointer;
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.3);
    }
    
    .game-card-transparent::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0) 70%);
        z-index: 1;
    }
    
    .game-card-transparent::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: url('https://www.dmoe.cc/random.php') no-repeat center center;
        background-size: cover;
        opacity: 0.1;
        z-index: 2;
    }
    
    .game-card-transparent:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.3);
    }
    
    /* 所有方案共用的图标和文字样式 */
    .game-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
        display: block;
    }
    
    .game-title {
        font-size: 1.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    
    .game-description {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    /* 转盘游戏样式 */
    .wheel-container {
        display: flex;
        justify-content: center;
        align-items: center;
        flex-direction: column;
    }
    
    .wheel {
        width: 300px;
        height: 300px;
        border-radius: 50%;
        position: relative;
        overflow: hidden;
        border: 8px solid #333;
        box-shadow: 0 0 20px rgba(0,0,0,0.3);
        margin: 2rem auto;
        background: #f0f0f0;
        transition: transform 3s cubic-bezier(0.2, 0.8, 0.3, 1);
    }
    
    .wheel-center {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 50px;
        height: 50px;
        background: #fff;
        border-radius: 50%;
        border: 4px solid #333;
        z-index: 10;
        box-shadow: 0 0 10px rgba(0,0,0,0.5);
        cursor: pointer;
        display: flex;
        justify-content: center;
        align-items: center;
        font-weight: bold;
    }
    
    .wheel-section {
        position: absolute;
        width: 50%;
        height: 50%;
        transform-origin: bottom right;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
    }
    
    .wheel-text {
        transform: rotate(45deg);
        text-align: center;
        width: 100px;
        margin-left: 30px;
        font-weight: bold;
        font-size: 12px;
        color: white;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.7);
    }
    
    /* 按钮样式 - 全局统一 */
    .stButton > button {
        background: linear-gradient(to right, rgb(128, 0, 128), rgb(255, 192, 203));
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.8rem 1.5rem;
        font-size: 1.1rem;
        font-weight: 600;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
        text-decoration: none;
        width: 100%;
        height: auto;
    }

    .stButton > button:hover {
        transform: translateY(-2px) scale(1.03);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
        background: linear-gradient(135deg, #5a439b, #d7a6c8);
    }

    .stButton > button:active {
        transform: translateY(1px);
    }

    .stButton > button:focus {
        outline: none;
        box-shadow: 0 0 0 3px rgba(101, 78, 163, 0.3);
    }

    /* 返回按钮 */
    .back-button {
        position: fixed;
        top: 1rem;
        left: 1rem;
        background: #f0f0f0;
        border: none;
        border-radius: 50%;
        width: 40px;
        height: 40px;
        cursor: pointer;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        z-index: 9999;
        font-size: 1.2rem;
        display: flex;
        align-items: center;
        justify-content: center;
        text-decoration: none;
        color: #333;
    }

    .back-button:hover {
        background: #e0e0e0;
    }

    /* 特殊按钮：决策按钮（首页） */
    .decision-btn-hero {
        position: relative;
        z-index: 2;
        padding: 1.2rem 2.5rem;
        font-size: 1.3rem;
        font-weight: 600;
        background: white;
        color: #654ea3;
        border: none;
        border-radius: 50px;
        cursor: pointer;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
    }

    .decision-btn-hero:hover {
        transform: translateY(-3px) scale(1.03);
        box-shadow: 0 15px 30px rgba(0,0,0,0.25);
    }

    .decision-btn-hero:active {
        transform: translateY(1px);
    }

    .decision-btn-hero::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
        transform: translateX(-100%);
        transition: transform 0.6s ease;
    }

    .decision-btn-hero:hover::after {
        transform: translateX(100%);
    }

    /* 粒子动画样式 */
    .particle-container {
        position: relative;
        height: 500px;
        display: flex;
        justify-content: center;
        align-items: center;
        overflow: hidden;
    }
    
    .dish-item {
        position: absolute;
        font-size: 1.5rem;
        font-weight: bold;
        opacity: 0;
        animation: floatIn 1s forwards;
    }
    
    @keyframes floatIn {
        to {
            opacity: 1;
            transform: translate(0, 0) scale(1);
        }
    }
    
    /* 动画效果 */
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.1); }
        100% { transform: scale(1); }
    }
    
    @keyframes fadeIn {
        from { opacity: 0.5; }
        to { opacity: 1; }
    }
    
    @keyframes rotateWheel {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
</style>
""", unsafe_allow_html=True)

# 初始化会话状态
if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'selected_dish' not in st.session_state:
    st.session_state.selected_dish = ""
if 'wheel_rotating' not in st.session_state:
    st.session_state.wheel_rotating = False
if 'wheel_rotation' not in st.session_state:
    st.session_state.wheel_rotation = 0
if 'selected_wheel_dish' not in st.session_state:
    st.session_state.selected_wheel_dish = ""
if 'wheel_start_time' not in st.session_state:
    st.session_state.wheel_start_time = 0

# 菜单数据
dishes = [
    "红烧肉", "宫保鸡丁", "麻婆豆腐", "糖醋排骨", 
    "鱼香肉丝", "回锅肉", "水煮鱼", "酸菜鱼", 
    "辣子鸡", "蚂蚁上树", "干煸豆角", "土豆丝", 
    "拍黄瓜", "凉拌木耳", "西红柿牛腩", "可乐鸡翅", 
    "蒜蓉粉丝蒸扇贝", "葱油拌面", "炸酱面", "小笼包", 
    "煎饼果子", "鸡蛋灌饼", "肉夹馍", "羊肉泡馍", 
    "牛肉面", "热干面", "肠粉", "白切鸡"
]

# 返回按钮组件
def back_button(target_page):
    # 使用HTML和CSS创建固定位置的返回按钮
    st.markdown(f"""
    <style>
    .back-btn-{target_page} {{
        position: fixed;
        top: 1rem;
        left: 1rem;
        background: #f0f0f0;
        border: none;
        border-radius: 50%;
        width: 40px;
        height: 40px;
        cursor: pointer;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        z-index: 9999;
        font-size: 1.2rem;
        display: flex;
        align-items: center;
        justify-content: center;
        text-decoration: none;
        color: #333;
    }}
    .back-btn-{target_page}:hover {{
        background: #e0e0e0;
    }}
    </style>
    """, unsafe_allow_html=True)
    
    if st.button("←", key=f"back_{target_page}", help="返回上一页"):
        # 重置相关状态
        if target_page == 'games':
            st.session_state.wheel_rotating = False
            st.session_state.wheel_start_time = 0
            st.session_state.selected_wheel_dish = ""
        elif target_page == 'result':
            st.session_state.particles_shown = False
        st.session_state.page = target_page
        st.rerun()

# 首页
def home_page():
    # 创建浮动装饰元素
    st.markdown("""
    <div class="floating-element" style="width: 80px; height: 80px; top: 10%; left: 10%; animation-delay: 0s;"></div>
    <div class="floating-element" style="width: 60px; height: 60px; top: 20%; right: 15%; animation-delay: 1s;"></div>
    <div class="floating-element" style="width: 100px; height: 100px; bottom: 15%; left: 20%; animation-delay: 2s;"></div>
    <div class="floating-element" style="width: 50px; height: 50px; bottom: 25%; right: 25%; animation-delay: 0.5s;"></div>
    """, unsafe_allow_html=True)
    
    # 主容器
    st.markdown("""
    <div class="hero-container">
        <div class="food-illustration" style="image-rendering: pixelated;">
            <img src="https://www.dmoe.cc/random.php" alt="美食图标" style="width: 150px; height: 150px; border-radius: 50%; image-rendering: pixelated;">
        </div>
        <h1 class="hero-title" style="color:#e6d9f2; text-shadow: 0 10px 10px rgba(0, 0, 0, 0.2);">今天吃什么？</h1>
        <p class="hero-subtitle" style="color: #000;">还在为每天的饮食选择而烦恼吗？让我们用科学的方法帮你做出决定，告别选择困难症</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 隐藏原有的按钮，但保留其功能
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎯 帮我决定！", key="decision_btn", use_container_width=True):
            # 随机选择一个菜品
            st.session_state.selected_dish = random.choice(dishes)
            st.session_state.page = 'result'
            st.rerun()

# 结果页 - 粒子动画展示
def result_page():
    # 添加返回按钮
    back_button('home')
    
    st.markdown('<h1 style="text-align: center;">🍽️ 美食推荐</h1>', unsafe_allow_html=True)
    
    # 粒子动画效果
    if 'particles_shown' not in st.session_state or not st.session_state.particles_shown:
        # 创建粒子动画
        particle_container = st.empty()
        
        # 随机选择多个菜品进行动画展示
        animation_dishes = random.sample(dishes, min(8, len(dishes)))
        
        # 构建粒子HTML
        particles_html = '<div class="particle-container">'
        
        for i, dish in enumerate(animation_dishes):
            # 随机初始位置
            start_x = random.randint(-200, 200)
            start_y = random.randint(-200, 200)
            
            # 最终聚焦位置（中心）
            end_x = 0
            end_y = 0
            
            # 随机延迟和动画时长
            delay = random.uniform(0, 1)
            duration = random.uniform(0.8, 1.5)
            
            particles_html += f'''
                <div class="dish-item" style="
                    --start-x: {start_x}px;
                    --start-y: {start_y}px;
                    --end-x: {end_x}px;
                    --end-y: {end_y}px;
                    --delay: {delay}s;
                    --duration: {duration}s;
                    transform: translate(var(--start-x), var(--start-y)) scale(0.1);
                    animation-delay: var(--delay);
                    animation-duration: var(--duration);
                ">{dish}</div>
            '''
        
        particles_html += '</div>'
        
        # 显示粒子动画
        particle_container = st.empty()
        html(particles_html, height=500, width=500)
        
        # 等待动画完成
        time.sleep(2)
        
        # 标记动画已完成
        st.session_state.particles_shown = True
        st.rerun()
    else:
        # 显示最终选定的菜品
        st.markdown(f'<div class="final-dish">🍽️ {st.session_state.selected_dish}</div>', unsafe_allow_html=True)
        
        # 庆祝动画
        st.balloons()
        
        st.markdown('<div class="continue-hint">👆 不满意</div>', unsafe_allow_html=True)
        
        # 继续按钮
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🎮 选择小游戏决定", key="game_btn", use_container_width=True):
                st.session_state.page = 'games'
                st.rerun()

# 游戏选择页
def games_page():
    # 添加返回按钮
    back_button('result')
    
    st.markdown('<h1 style="text-align: center;">🎮 小游戏选择</h1>', unsafe_allow_html=True)
    
    st.markdown(f"<p style='text-align: center; font-size: 1.2rem;'>当前菜品: {st.session_state.selected_dish}</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # 使用透明背景方案（推荐）
        st.markdown('''
        <div class="game-card-transparent">
            <div class="game-icon">🎡</div>
            <div class="game-title">转盘游戏</div>
            <div class="game-description">转动转盘决定菜品</div>
        </div>
        ''', unsafe_allow_html=True)
        
        if st.button("开始转盘游戏", key="wheel_btn", use_container_width=True):
            st.session_state.page = 'wheel'
            st.rerun()
    
    with col2:
        # 使用渐进式玻璃效果方案
        st.markdown('''
        <div class="game-card-transparent">
            <div class="game-icon">✌️</div>
            <div class="game-title">石头剪刀布</div>
            <div class="game-description">猜拳决定菜品</div>
        </div>
        ''', unsafe_allow_html=True)
        
        if st.button("开始猜拳游戏", key="rps_btn", use_container_width=True):
            st.session_state.page = 'rps'
            st.rerun()

def wheel_page():
    # 添加返回按钮
    back_button('games')

    st.markdown('<h1 style="text-align: center;">🎡 转盘游戏</h1>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; padding: 2rem; font-size: 1.2rem; color: #666;">
        🔄 转盘游戏正在开发中<br>
        <span style="font-size: 0.9rem; color: #666;">预计下周上线，感谢耐心等待！</span>
    </div>
    """, unsafe_allow_html=True)

def create_svg_wheel(wheel_dishes, rotation_angle):
    """创建SVG转盘"""
    svg_width = 400
    svg_height = 400
    radius = 180
    center_x = svg_width // 2
    center_y = svg_height // 2
    
    # 定义颜色列表
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD', '#98D8C8', '#F7DC6F']
    
    # 构建SVG内容
    svg_content = f'''
    <svg width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}" xmlns="http://www.w3.org/2000/svg">
        <!-- 转盘背景 -->
        <circle cx="{center_x}" cy="{center_y}" r="{radius}" fill="#f0f0f0" stroke="#333" stroke-width="8"/>
        
        <!-- 扇形区域 -->
    '''
    
    for i, dish in enumerate(wheel_dishes):
        color = colors[i % len(colors)]
        start_angle = i * (360 / len(wheel_dishes))
        end_angle = (i + 1) * (360 / len(wheel_dishes))
        
        # 计算扇形路径
        start_rad = math.radians(start_angle)
        end_rad = math.radians(end_angle)
        
        x1 = center_x + radius * math.cos(start_rad)
        y1 = center_y - radius * math.sin(start_rad)
        x2 = center_x + radius * math.cos(end_rad)
        y2 = center_y - radius * math.sin(end_rad)
        
        # 创建扇形路径
        large_arc_flag = 0 if (end_angle - start_angle) <= 180 else 1
        
        path_data = f"M {center_x} {center_y} L {x1} {y1} A {radius} {radius} 0 {large_arc_flag} 1 {x2} {y2} Z"
        
        # 应用旋转到路径
        rotated_path_data = f"M {center_x} {center_y} L {x1} {y1} A {radius} {radius} 0 {large_arc_flag} 1 {x2} {y2} Z"
        
        svg_content += f'''
        <path d="{rotated_path_data}" fill="{color}" stroke="white" stroke-width="2" transform="rotate({rotation_angle}, {center_x}, {center_y})"/>
        '''
        
        # 添加文本标签
        mid_angle = (start_angle + end_angle) / 2
        mid_rad = math.radians(mid_angle)
        text_radius = radius * 0.7
        text_x = center_x + text_radius * math.cos(mid_rad)
        text_y = center_y - text_radius * math.sin(mid_rad)
        
        # 文本也需要旋转
        svg_content += f'''
        <text x="{text_x}" y="{text_y}" 
              font-size="14" 
              fill="white" 
              text-anchor="middle" 
              dominant-baseline="central"
              transform="rotate({-mid_angle + rotation_angle}, {text_x}, {text_y})"
              font-weight="bold"
              text-shadow="1px 1px 2px rgba(0,0,0,0.7)">
            {dish}
        </text>
        '''
    
    # 添加指针（固定不动）
    svg_content += f'''
        <line x1="{center_x}" y1="{center_y}" x2="{center_x}" y2="{center_y - 150}" 
              stroke="#333" stroke-width="10" marker-end="url(#arrow)" />
        <defs>
            <marker id="arrow" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto" markerUnits="strokeWidth">
                <path d="M0,0 L10,5 L0,10 Z" fill="#333" />
            </marker>
        </defs>
    '''
    
    # 关闭SVG
    svg_content += '</svg>'
    
    return svg_content

def rps_page():
    # 添加返回按钮
    back_button('games')

    st.markdown('<h1 style="text-align: center;">✌️ 石头剪刀布</h1>', unsafe_allow_html=True)
    
    st.markdown(f"<p style='text-align: center; font-size: 1.2rem;'>当前菜品: {st.session_state.selected_dish}</p>", unsafe_allow_html=True)

    # 初始化游戏状态
    if 'rps_result' not in st.session_state:
        st.session_state.rps_result = None
    if 'rps_final_dish' not in st.session_state:
        st.session_state.rps_final_dish = ""

    # 如果已经有结果，显示结果和操作按钮
    if st.session_state.rps_result:
        st.success(f"{st.session_state.rps_result} 今晚就吃 {st.session_state.rps_final_dish} 吧！")
        st.balloons()

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 重新猜拳", key="replay_btn"):
                st.session_state.rps_result = None
                st.session_state.rps_final_dish = ""
                st.rerun()
        with col2:
            if st.button("🏠 回到首页", key="home_btn"):
                st.session_state.page = 'home'
                st.rerun()
    else:
        # 显示出拳选项
        st.markdown("### 请选择你的出拳：")

        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("✊ 石头", key="rock_btn", use_container_width=True):
                play_rps("石头")
        with col2:
            if st.button("✌️ 剪刀", key="scissors_btn", use_container_width=True):
                play_rps("剪刀")
        with col3:
            if st.button("✋ 布", key="paper_btn", use_container_width=True):
                play_rps("布")


def play_rps(player_choice):
    choices = ["石头", "剪刀", "布"]
    computer_choice = random.choice(choices)

    # 判断胜负
    if player_choice == computer_choice:
        result = f"平局！你出{player_choice}，系统出{computer_choice}"
        final_dish = st.session_state.selected_dish
    elif (player_choice == "石头" and computer_choice == "剪刀") or \
         (player_choice == "剪刀" and computer_choice == "布") or \
         (player_choice == "布" and computer_choice == "石头"):
        result = f"你赢了！🎉 你出{player_choice}，系统出{computer_choice}"
        remaining_dishes = [d for d in dishes if d != st.session_state.selected_dish]
        final_dish = random.choice(remaining_dishes)
    else:
        result = f"你输了！😔 你出{player_choice}，系统出{computer_choice}"
        final_dish = st.session_state.selected_dish

    # 保存结果
    st.session_state.rps_result = result
    st.session_state.rps_final_dish = final_dish
    st.rerun()

# 主程序
def main():
    if st.session_state.page == 'home':
        home_page()
    elif st.session_state.page == 'result':
        result_page()
    elif st.session_state.page == 'games':
        games_page()
    elif st.session_state.page == 'wheel':
        wheel_page()
    elif st.session_state.page == 'rps':
        rps_page()

if __name__ == "__main__":
    # 初始化粒子动画状态
    if 'particles_shown' not in st.session_state:
        st.session_state.particles_shown = False
    main()