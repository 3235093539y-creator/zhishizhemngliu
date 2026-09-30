# web-json
{
  "document_version": "1.0-2026-09-30",
  "project": {
    "id": "HoloCrystalButterflyWeb_V3",
    "mode": "cross_media_translation",
    "status": "verified"
  },
  "sources": [
    {
      "id": "S01",
      "role": "style_reference",
      "locator": "image_fed7d3.jpg",
      "scope": "UI排版与背景蓝图",
      "evidence_type": "visible_observation",
      "verified": true
    },
    {
      "id": "S02",
      "role": "style_reference",
      "locator": "image_0948a0.jpg",
      "scope": "主体模型材质",
      "evidence_type": "visible_observation",
      "verified": true
    }
  ],
  "style_card": {
    "id": "Crystal_Blueprint_Interactive_V3",
    "version": "3.0",
    "identity": "深蓝至深粉渐变的全息液态水晶蝴蝶与赛博科幻蓝图交互系统",
    "applicable_to": [
      "Web交互落地页",
      "赛博朋克数据可视化",
      "数字艺术特效展示"
    ],
    "not_applicable_to": [
      "平面静态海报",
      "低信息密度极简网页",
      "写实生物图鉴"
    ],
    "core_rule_ids": [
      "R01",
      "R02",
      "R03",
      "R04",
      "R05"
    ],
    "consistency_anchors": [
      "深蓝与深粉（洋红）交织的光照渐变",
      "透射玻璃材质与科技发光线框叠加",
      "暗黑蓝图网格底纹",
      "闪耀星芒耀斑粒子",
      "HUD玻璃面板与动态遥测数据"
    ],
    "analysis": {
      "A": {
        "style_identity": "结合仿生学透明形态、科幻发光线框与霓虹色彩渐变的顶级交互终端"
      },
      "B": {
        "color": "深邃纯黑底色，主光照采用深科幻蓝（#0066ff）与深粉/洋红（#ff1493），通过材质折射形成流动的双色渐变，辅以冷青色UI点缀",
        "light": "自建多色高光环境映射（Intensity: 6.0），配合场景中两颗高强度（Intensity: 15）的深蓝/深粉双色点光源绕极公转，产生极高对比度的色散与流光溢彩",
        "composition": "三维主体绝对居中，四周环绕微小字号的参数面板与绝对定位的十字准星",
        "scale": "主体3D蝴蝶占据核心巨大视野，对比HUD中9px-12px的极细微缩数据流排版"
      },
      "C": {
        "rendering": "PBR物理透射渲染（MeshPhysicalMaterial）作为主体玻璃基底，外部包裹加法混合（AdditiveBlending）的科技线框",
        "edges": "背景蓝图极度锐利，蝴蝶本体受材质折射影响边缘呈现液态光晕，发光线框勾勒精细翅脉轮廓",
        "depiction_level": "主体内部包含发光的神经核心（Neural Core），外围包含波浪状雕刻翅膀；底层UI包含滚动的动态十六进制乱码",
        "texture": "极透玻璃折射、霓虹发光材质（Emissive）、全息数字颗粒与毛玻璃（backdrop-blur）"
      },
      "D": {
        "subject_relations": "晶体蝴蝶如同被高能激光与虚拟网格扫描的科幻标本，实时反馈飞行与生理数据"
      },
      "E": {
        "density": "画面中央为高亮且不断游移变色的视觉中心，底部及左右两侧为极高密度的文本与数据流矩阵",
        "attention_anchors": "深蓝至深粉流转的水晶高光区 > 底部呼吸闪烁的测谎仪数据条 > 闪烁的星芒粒子",
        "tension": "生物有机的呼吸扇翅节奏 vs 冰冷几何的准星扫描与数据跳动"
      }
    }
  },
  "rules": [
    {
      "id": "R01",
      "layer": "style",
      "variability": "core",
      "required": true,
      "source_ids": ["S02"],
      "scope": ["主体光影材质"],
      "condition": "3D渲染主体时",
      "text": "必须使用物理透射材质（Transmission: 0.98, IOR: 1.55）配合超高强度环境光。场景中需布置一对深科幻蓝与洋红深粉的运动点光源，在透明体表面折射出蓝粉交融的多重渐变。模型需附加 AdditiveBlending 模式的科技线框。",
      "requires": [],
      "excludes": [],
      "check": "检查主体是否具备玻璃质感、强烈的蓝粉双色流光渐变，以及清晰的叠加科技线框。",
      "status": "verified"
    },
    {
      "id": "R02",
      "layer": "style",
      "variability": "core",
      "required": true,
      "source_ids": ["S01", "S02"],
      "scope": ["全图色彩与光影"],
      "condition": "全局环境",
      "text": "强制纯黑底色。背景中漂浮四角星芒耀斑粒子。HUD 文本部分发光（glow-text），强调科技蓝与粉红的赛博朋克对比。",
      "requires": [],
      "excludes": [],
      "check": "检查深色底、四角星芒粒子以及界面的霓虹光晕效果。",
      "status": "verified"
    },
    {
      "id": "R03",
      "layer": "presentation",
      "variability": "project_locked",
      "required": true,
      "source_ids": ["S01"],
      "scope": ["前端排版 UI"],
      "condition": "全局视口",
      "text": "UI采用毛玻璃拟态与细微发光边框。底部需高密度多列数据排版，强制使用等宽字体（Monospace, 9-10px）。集成 INSPECT、CALIBRATE 等功能按钮及其交互日志更新。",
      "requires": [],
      "excludes": [],
      "check": "检查微小字体排版、响应式布局及终端功能按钮的存在。",
      "status": "verified"
    },
    {
      "id": "R04",
      "layer": "presentation",
      "variability": "conditional",
      "required": true,
      "source_ids": [],
      "scope": ["交互逻辑"],
      "condition": "鼠标事件与点击事件",
      "text": "3D主体跟随鼠标执行 Clamp 限幅视差移动（防止越界）。点击 INSPECT 需实现相机的 FOV 平滑变焦；点击 CALIBRATE 需触发全息扫描激光重置视差。",
      "requires": [],
      "excludes": [],
      "check": "测试鼠标跟随限制、变焦特写以及激光扫描效果是否正常生效。",
      "status": "verified"
    },
    {
      "id": "R05",
      "layer": "content",
      "variability": "conditional",
      "required": true,
      "source_ids": [],
      "scope": ["子系统面板"],
      "condition": "激活 GEN-ARCHIVE",
      "text": "触发时主界面隐去，显示大面积深度模糊的背景（Blur-xl）。子页包含动态 CSS 均衡器柱状图、JavaScript 定时驱动的 DNA 序列无限滚动。",
      "requires": [],
      "excludes": [],
      "check": "验证子页淡入淡出、DNA无缝滚动及音频风格条形图动画。",
      "status": "verified"
    }
  ],
  "task": {
    "theme": "深蓝/深粉渐变的霓虹科幻液态水晶蝴蝶终端",
    "purpose": "展示具有顶级光影渐变材质与丰富交互功能的科幻 Web 应用",
    "audience": "UI/UX 设计师、数字艺术家、科幻粉丝",
    "subjects": ["蓝粉渐变全息水晶蝴蝶"],
    "actions_or_states": ["动态蓝粉双色光照游走", "翅膀自然拍打", "响应视差", "变焦特写"],
    "environment": "科技扫描蓝图屏幕与重度毛玻璃界面",
    "object_relations": ["透明蝴蝶在多维强光源下折射出赛博朋克色彩网格"],
    "exact_text": ["LEPIDOPTERA_SYNTHESIS", "atmósfera misteriosa y futurista", "CALIBRATE", "INSPECT"],
    "project_locks": ["纯前端技术栈 (HTML/Tailwind/Three.js)", "暗黑系霓虹光照模型"],
    "allowed_changes": ["乱码生成内容", "星芒的初始分布"],
    "active_rule_ids": ["R01", "R02", "R03", "R04", "R05"],
    "optional_rule_ids": [],
    "assumptions": []
  },
  "output": {
    "medium": "交互式 Web 单页应用 (HTML)",
    "aspect_ratio": "Fluid/响应式",
    "count": 1,
    "layout_mode": "HUD 叠加图层",
    "language": "en/es"
  },
  "extensions": {
    "typography": {
      "font": "JetBrains Mono + Rajdhani",
      "features": "大写字母追踪宽间距，科幻风极小排版"
    },
    "brand": null,
    "data": {
      "simulation": "实时生成并滚动的十六进制操作日志、DOM级动态数据更新 (Hz, %)"
    },
    "series": null,
    "motion": {
      "3D": "公转点光源、限幅视差 Lerp、FOV 推拉变焦、Sine 曲线振翅",
      "2D": "打字机进度引导、元素级过渡淡入"
    }
  },
  "generation": {
    "tool": "Three.js + Tailwind CSS",
    "model_version": "Gemini 3.1 Pro",
    "seed": null,
    "reference_inputs": [
      "image_fed7d3.jpg",
      "image_0948a0.jpg"
    ],
    "prompt": "基于用户需求构建最终单页Web配置。融合暗黑高密度排版与极致水晶材质。核心渲染管线启用环境光反射系数 Intensity 6.0，增设深蓝与深粉交织的双公转光源，在 PBR 透射材质上形成流转的双重渐变。主体附加加法混合发光科技线框。绑定交互数据面板，提供 FOV特写、激光校准功能与严格的视差钳制逻辑。",
    "negative_constraints": [
      "不可使用外部纹理贴图图片",
      "禁止使用旧版粗糙多边形生成法",
      "禁止背景呈现过量饱和度（保持纯黑托底）"
    ]
  },
  "review": {
    "status": "verified",
    "style": ["满足 (已实现极致的深蓝-深粉渐变光效与科技网格叠加)"],
    "content": ["满足 (主体模型有机细节与 UI 文字系统正确对应)"],
    "locks": ["满足 (原生代码实现所有特效及事件控制)"],
    "delivery": ["满足 (规则提取完毕)"]
  },
  "revision": {
    "parent_version": "2.0",
    "target_changes": [
      "重构光照系统：引入高强度深蓝（#0066ff）与洋红（#ff1493）点光源交汇",
      "强化赛博科技感：在 PBR 材质之上新增 AdditiveBlending 发光科技线框叠加",
      "植入神经核：添加蝴蝶躯干内的自发光能量核",
      "提升环境映射：增强 EnvMap intensity 扩大折射强度"
    ],
    "affected_rule_ids": ["R01", "R02"],
    "protected_rule_ids": ["R03", "R04", "R05"],
    "change_log": ["2026-09-30: 材质与光照系统全面升级为赛博朋克深蓝-深粉渐变版，新增科技线框网格映射系统。"]
  }
}
```eof
