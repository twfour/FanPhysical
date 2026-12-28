#!/usr/bin/env python3
"""Backfill the shared learning loop for JSON-backed physics problems.

The script deliberately derives content from each problem's taxonomy, skills,
existing solution, and animation parameters. It does not replace hand-written
content. Existing exploration, real-life, exam, and review blocks are kept.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROBLEM_DIR = ROOT / "data" / "problems"
HTML_PATH = ROOT / "classical-mechanics-demo.html"
EXCLUDED_CHAPTERS = {"必修二结业测试"}
HANDCRAFTED_LEARNING_CYCLE_IDS = {
    "lesson12_course_01_reference_plane",
    "lesson12_course_02_well_throw",
}
GENERATOR_ID = "backfill_learning_content_v1"
# Imported challenge-book pages are curated independently. Keeping them out of
# this generic backfill also prevents placeholder imports from reshaping the
# learning paths of the established lesson bank.
LEARNING_CONTENT_EXCLUDED_PREFIXES = ()

COMPETITION_TRACKS = {
    "gravitation": {
        "mathTools": ["参数比例与无量纲化", "一元函数极值", "必要时使用简单微积分"],
        "upgrade": "从圆轨道直接计算升级到椭圆轨道、有效势能、摄动或观测反演。",
        "boundary": "不默认要求广义相对论；陌生轨道公式必须由题面给出或从守恒关系推出。",
    },
    "orbit-transfer": {
        "mathTools": ["矢量分解", "参数方程", "能量与角动量联立"],
        "upgrade": "从单次变轨判断升级到多次点火、转移轨道和燃料约束。",
        "boundary": "先掌握二体模型；有限推力、摄动和三体效应只在题面提供信息时使用。",
    },
    "projectile-motion": {
        "mathTools": ["参数方程", "一元函数极值", "小量近似"],
        "upgrade": "从水平与竖直分解升级到包络线、最值、移动边界或阻力修正。",
        "boundary": "无阻力模型与含阻力模型必须分开；不把微分方程当作默认先修知识。",
    },
    "circular-motion": {
        "mathTools": ["矢量投影", "一元函数极值", "角动量与能量联立"],
        "upgrade": "从径向受力升级到非惯性系、变半径约束、角动量或稳定性判断。",
        "boundary": "向心力仍是径向合力；科里奥利力等内容只在参考系确实需要时引入。",
    },
    "constraint-system": {
        "mathTools": ["矢量投影", "几何微分", "多变量约束的参数化"],
        "upgrade": "从单根绳长约束升级到多约束、瞬时速度关系和分段接触。",
        "boundary": "先从几何恒等式推导，不把端点速度大小直接判为相等。",
    },
    "work-energy": {
        "mathTools": ["函数图像面积", "简单定积分", "一元函数极值"],
        "upgrade": "从恒力做功升级到变力功、功率约束和多阶段能量转化。",
        "boundary": "积分只用于变力功或连续变化量；能量系统边界仍须先明确。",
    },
    "energy-conservation": {
        "mathTools": ["函数极值", "简单定积分", "近似展开"],
        "upgrade": "从两状态守恒升级到有效势能、稳定平衡和多阶段约束。",
        "boundary": "机械能守恒必须先检查非保守力；不能因数学形式漂亮而省略系统判断。",
    },
}


MODEL_PROFILES = {
    "accelerated-frame": {
        "first": "先统一参考系，再写相对位置、相对速度和相对加速度",
        "principle": r"\[\vec a_{\mathrm{rel}}=\vec a_A-\vec a_B\]",
        "misconception": "把不同参考系中的速度或加速度直接放进同一个方程",
        "invariant": "参考系一旦选定，同一阶段内所有位置、速度和加速度都必须相对该参考系定义",
        "reality": "车厢中的观察与制动安全",
        "scene": "在加速列车、制动车厢或电梯中观察物体时，人会自然地以车厢为参照描述运动。车辆安全系统也会持续计算目标相对本车的位置和速度。",
        "mapping": "题目中的运动物体对应车辆或乘客，参考物对应车厢，题设的追及或偏移条件对应现实中的相对距离边界。",
        "factors": ["真实车辆的加速度可能随时间变化。", "传感器延迟和测距误差会改变安全余量。"],
        "resource": "vector",
    },
    "circular-motion": {
        "first": "先标出圆心方向，再判断哪些实际力提供径向合力",
        "principle": r"\[\sum F_r=m\frac{v^2}{r}=m\omega^2r\]",
        "misconception": "把向心力当成物体额外受到的一种力",
        "invariant": "无论装置怎样变化，径向合力都必须等于质量与向心加速度的乘积",
        "reality": "弯道、转盘与旋转设备",
        "scene": "车辆转弯、离心机、游乐设施和工业转盘都需要由接触力或约束力持续改变速度方向。",
        "mapping": "题目中的圆心、半径和转速对应设备的旋转轴、工作半径和运行转速；支持力、摩擦力或拉力对应现实中的结构载荷。",
        "factors": ["现实接触面的摩擦系数会随材料和温度变化。", "高速转动还要考虑振动、形变和安全系数。"],
        "resource": "circular",
    },
    "collision-energy": {
        "first": "先确定碰撞系统和碰撞前后两个瞬间，再分别检查动量与能量条件",
        "principle": r"\[\sum\vec p_{\mathrm i}=\sum\vec p_{\mathrm f}\]",
        "misconception": "默认所有碰撞都同时满足机械能守恒",
        "invariant": "短时碰撞先检查系统外力冲量；动能是否守恒需要由碰撞性质另行判断",
        "reality": "车辆碰撞与防护结构",
        "scene": "汽车吸能区、头盔和缓冲包装都通过延长碰撞时间、控制形变和重新分配能量来降低峰值载荷。",
        "mapping": "题目中的碰撞物体对应车辆或防护部件，速度变化对应事故前后状态，损失的机械能对应形变、热和声等内能。",
        "factors": ["真实碰撞通常包含转动和多次接触。", "材料的非线性形变会改变恢复系数。"],
        "resource": "work",
    },
    "constraint-system": {
        "first": "先写长度、接触或几何约束，再把各物体速度投影到共同约束方向",
        "principle": r"\[v_A\cos\alpha=v_B\cos\beta\]",
        "misconception": "把两个端点的速度大小直接判为相等",
        "invariant": "约束只要求沿有效约束方向的速度分量满足同一个几何关系",
        "reality": "起重滑轮与机械连杆",
        "scene": "起重机钢索、健身器械滑轮和机械连杆通过固定长度或固定接触关系，把一个部件的运动传递给另一个部件。",
        "mapping": "题目中的轻绳或轻杆对应现实中的钢索与连杆，端点速度对应执行器和负载的运动速度。",
        "factors": ["真实绳索会伸长并具有质量。", "滑轮轴承摩擦会使两侧张力不再严格相等。"],
        "resource": "vector",
    },
    "conveyor-energy": {
        "first": "先分清物体对地位移、传送带位移和接触面的相对滑动路程",
        "principle": r"\[Q=f_k s_{\mathrm{rel}}\]",
        "misconception": "把摩擦生热直接写成摩擦力乘物体对地位移",
        "invariant": "摩擦生热由接触面的相对路程决定，机械能变化由研究系统所受外力功决定",
        "reality": "物流传送带与分拣线",
        "scene": "物流中心的传送带需要让货物加速、减速或转向，同时控制打滑、磨损和电机能耗。",
        "mapping": "题目中的物块对应货物，传送带速度对应输送速度，摩擦做功和热量对应电机输出、货物机械能变化与接触损耗。",
        "factors": ["真实摩擦系数会随包装材料变化。", "电机和传动机构自身也存在能量损耗。"],
        "resource": "mechanical",
    },
    "curve-kinematics": {
        "first": "先在轨迹上标出速度切线方向，再由速度变化判断加速度方向",
        "principle": r"\[\vec v=\frac{\mathrm d\vec r}{\mathrm dt},\qquad \vec a=\frac{\mathrm d\vec v}{\mathrm dt}\]",
        "misconception": "认为速度方向总与合力或加速度方向相同",
        "invariant": "曲线运动中瞬时速度沿轨迹切线，加速度指向速度矢量变化的方向",
        "reality": "道路轨迹规划与运动追踪",
        "scene": "无人机、运动相机和导航软件会从连续位置数据重建速度方向与转弯趋势，用于轨迹控制和风险预测。",
        "mapping": "题目中的轨迹与速度箭头对应定位数据和瞬时运动方向，加速度对应控制系统改变速度矢量的效果。",
        "factors": ["采样频率会影响速度和曲率估计。", "风、路面和控制延迟会使实际轨迹偏离理想曲线。"],
        "resource": "vector",
    },
    "elastic-force": {
        "first": "先确定弹簧原长和形变量，再判断弹力方向及连接关系",
        "principle": r"\[F=kx\]",
        "misconception": "把弹簧当前长度直接当作形变量",
        "invariant": "弹性限度内，弹力大小由相对原长的形变量决定，方向总指向恢复形变",
        "reality": "测力计、减振器与弹性支承",
        "scene": "弹簧测力计、车辆悬架和设备减振支座都利用弹性元件把形变转化为可预测的恢复力。",
        "mapping": "题目中的弹簧对应弹性元件，形变量对应传感器位移，弹力对应载荷或恢复力。",
        "factors": ["真实弹簧可能存在滞后和内耗。", "超过弹性限度后胡克定律不再适用。"],
        "resource": "spring",
    },
    "energy-conservation": {
        "first": "先选系统并检查是否只有保守力做功，再比较初末机械能",
        "principle": r"\[E_{k1}+E_{p1}=E_{k2}+E_{p2}\]",
        "misconception": "看到速度和高度变化就直接使用机械能守恒",
        "invariant": "机械能是否守恒取决于系统边界和非保守力做功，而不是取决于轨迹形状",
        "reality": "过山车与储能装置",
        "scene": "过山车、抽水蓄能和弹簧储能装置都在动能与势能之间转换，并通过摩擦和驱动补偿能量损失。",
        "mapping": "题目中的高度、速度和弹性形变对应设备的重力势能、动能和弹性势能状态。",
        "factors": ["空气阻力和滚动摩擦会造成机械能损失。", "真实设备还要满足结构强度和舒适性约束。"],
        "resource": "mechanical",
    },
    "force-equilibrium": {
        "first": "先隔离研究对象，只画它实际受到的力，再按方向列平衡方程",
        "principle": r"\[\sum F_x=0,\qquad \sum F_y=0\]",
        "misconception": "把相互作用力同时画在同一个研究对象上",
        "invariant": "平衡条件要求同一研究对象所受全部外力的矢量和为零",
        "reality": "支架、吊装与建筑静力",
        "scene": "吊灯支架、起重吊索和建筑节点都需要在静止状态下让各方向载荷彼此平衡。",
        "mapping": "题目中的物体对应结构节点，绳、杆和接触面对应现实支承，弹力与重力对应结构内力和外载荷。",
        "factors": ["真实结构的连接点并非完全光滑或刚性。", "载荷波动会使静力问题转化为动力问题。"],
        "resource": "vector",
    },
    "gravitation": {
        "first": "先确定中心天体、距离是球心距还是高度，再写万有引力关系",
        "principle": r"\[F=G\frac{Mm}{r^2}\]",
        "misconception": "把距地面高度直接代入万有引力公式中的球心距",
        "invariant": "球对称天体外部的引力由中心距离和中心天体质量决定",
        "reality": "卫星测轨与行星参数反演",
        "scene": "航天测控通过卫星轨道周期、距离和速度反推出中心天体的引力参数，并用于轨道预报。",
        "mapping": "题目中的中心天体和卫星对应真实行星与航天器，轨道半径和周期对应测轨数据。",
        "factors": ["真实天体并非完全球对称。", "多天体摄动会使轨道缓慢偏离理想二体模型。"],
        "resource": "gravity",
    },
    "kinematics": {
        "first": "先统一正方向、初始时刻和各阶段边界，再写分段运动方程",
        "principle": r"\[v=v_0+at,\qquad x=v_0t+\frac12at^2\]",
        "misconception": "跨越加速度变化的阶段仍使用同一个匀变速公式",
        "invariant": "每个匀变速阶段都由该阶段的初始状态和加速度唯一确定，并在边界处保持位置连续",
        "reality": "车辆制动与追及预警",
        "scene": "汽车防碰系统利用相对距离、速度和制动加速度预测最小间距，并在达到危险边界前报警。",
        "mapping": "题目中的运动物体对应车辆，相遇或停止条件对应现实中的碰撞边界和停车位置。",
        "factors": ["驾驶员反应时间会增加制动距离。", "路面附着条件会改变可实现的减速度。"],
        "resource": "vector",
    },
    "multi-star-system": {
        "first": "先确定共同质心，再对每个天体分别写质心关系和向心动力学",
        "principle": r"\[m_1r_1=m_2r_2,\qquad \omega_1=\omega_2\]",
        "misconception": "认为质量不同的双星具有不同角速度",
        "invariant": "稳定双星绕共同质心转动，角速度相同而轨道半径与质量成反比",
        "reality": "双星观测与恒星质量测量",
        "scene": "天文学家通过双星的周期、轨道尺度和质心位置估算两颗恒星的质量。",
        "mapping": "题目中的两颗或多颗星对应观测天体，轨道半径和周期对应天文测量数据。",
        "factors": ["真实轨道常为椭圆而非圆。", "观测到的是轨道在天空平面的投影。"],
        "resource": "gravity",
    },
    "orbit-transfer": {
        "first": "先标出点火位置和点火前后轨道，再判断速度突变方向与新轨道形状",
        "principle": r"\[v^2=GM\left(\frac2r-\frac1a\right)\]",
        "misconception": "认为加速点火后航天器会立刻移动到更高圆轨道",
        "invariant": "瞬时点火改变速度而不改变当时位置，新轨道必须通过点火点",
        "reality": "卫星变轨与深空任务设计",
        "scene": "卫星升轨、交会对接和行星探测都通过短时点火改变轨道能量和远近地点。",
        "mapping": "题目中的点火点、圆轨道和转移椭圆对应真实任务的机动时刻与轨道段。",
        "factors": ["真实点火持续一定时间而非瞬时。", "任务设计还要考虑相位、燃料和摄动。"],
        "resource": "orbit",
    },
    "projectile-motion": {
        "first": "先选坐标轴，把运动分解为互相独立且等时的水平、竖直分运动",
        "principle": r"\[x=v_{0x}t,\qquad y=v_{0y}t+\frac12gt^2\]",
        "misconception": "把轨迹方向误当成恒定的受力方向",
        "invariant": "忽略空气阻力时，水平和竖直分运动共享同一时间，竖直加速度始终为重力加速度",
        "reality": "球类轨迹与抛投定位",
        "scene": "篮球投篮、消防水流和物资抛投都需要由初速度、方向和落差预测轨迹。",
        "mapping": "题目中的抛体对应球、水滴或物资，初速度和落点约束对应现实中的发射条件与目标区域。",
        "factors": ["空气阻力会缩短射程并改变轨迹。", "物体自旋可能产生额外升力。"],
        "resource": "vector",
    },
    "river-crossing": {
        "first": "先区分船相对水、水相对岸和船相对岸的速度",
        "principle": r"\[\vec v_{\mathrm{船/岸}}=\vec v_{\mathrm{船/水}}+\vec v_{\mathrm{水/岸}}\]",
        "misconception": "把船头方向直接当成船相对岸的航迹方向",
        "invariant": "三种速度始终满足矢量和，渡河时间由对岸方向的速度分量决定",
        "reality": "渡船航线与侧风修正",
        "scene": "渡船、无人机和飞机都需要用自身相对介质的速度抵消水流或侧风，才能到达预定位置。",
        "mapping": "题目中的船速和水速对应载具相对介质速度与介质漂移速度，河宽对应必须跨越的横向距离。",
        "factors": ["真实流速会随位置和时间变化。", "载具速度存在功率上限和操纵延迟。"],
        "resource": "vector",
    },
    "spring-energy": {
        "first": "先把弹簧纳入系统，确定原长、形变量和初末状态",
        "principle": r"\[E_{p,s}=\frac12kx^2\]",
        "misconception": "用弹簧弹力的末值直接乘位移计算变力功",
        "invariant": "理想弹簧的弹性势能只由形变量决定，弹力做功等于弹性势能减少量",
        "reality": "弹簧发射器与缓冲机构",
        "scene": "弹簧发射器、车辆缓冲器和机械储能装置利用弹性形变暂存能量，再把能量释放给运动部件。",
        "mapping": "题目中的弹簧和物块对应储能元件与负载，压缩量和速度对应储能状态和释放效果。",
        "factors": ["真实弹簧存在质量和内耗。", "碰撞、摩擦和限位结构会带来额外能量损失。"],
        "resource": "spring",
    },
    "track-transition": {
        "first": "先按轨道接触、脱离和抛体阶段分段，并在连接点使用共同状态量",
        "principle": r"\[E_1+W_{\mathrm{nc}}=E_2,\qquad \sum F_r=m\frac{v^2}{r}\]",
        "misconception": "只用能量求速度而不检查支持力或脱离条件",
        "invariant": "能量关系决定速度大小，径向动力学和几何条件决定能否继续沿轨道运动",
        "reality": "过山车轨道与跳台设计",
        "scene": "过山车、滑雪跳台和测试轨道需要同时满足能量、接触力和离轨后抛体轨迹的约束。",
        "mapping": "题目中的圆弧、斜面和离轨点对应真实轨道几何，支持力和速度对应结构载荷与安全边界。",
        "factors": ["真实轨道存在滚动阻力和空气阻力。", "乘员舒适性还限制加速度及其变化率。"],
        "resource": "track",
    },
    "work-energy": {
        "first": "先确定研究对象和过程，再逐一判断各力做功的正负",
        "principle": r"\[\sum W=\Delta E_k\]",
        "misconception": "把某一个力的功直接等同于动能变化",
        "invariant": "合力总功等于动能变化；某种能量的变化必须与对应做功过程匹配",
        "reality": "车辆动力、制动与能耗",
        "scene": "车辆加速、制动、起重和工业驱动都需要把功率输入与速度变化、阻力损耗和工作时间联系起来。",
        "mapping": "题目中的力、位移、速度和功率对应现实设备的驱动力、行程、运行状态和能源输出。",
        "factors": ["真实驱动系统存在效率损失。", "阻力和输出功率通常随速度变化。"],
        "resource": "work",
    },
}


MODEL_PROFILES.update({
    "pendulum-forced-vibration": {
        "first": "先区分自由振动与受迫振动，再确定有效摆长、等效重力、固有频率和驱动频率",
        "principle": r"\[T_0=2\pi\sqrt{\frac{L}{g_{效}}},\qquad f_{稳态}=f_{驱}\]",
        "misconception": "把受迫振动频率误认为固有频率，或把振幅变化误判为周期变化",
        "invariant": "小角单摆的固有周期由系统参数决定；稳定受迫振动的频率由驱动力决定，频率接近时振幅显著增大",
        "reality": "摆钟校准、结构减振与旋转机械故障诊断",
        "scene": "摆钟、发动机转速计、建筑调谐质量阻尼器和机械共振筛都利用或抑制振动系统对周期驱动的响应。",
        "mapping": "题目中的摆长、固有频率、驱动频率和阻尼分别对应现实设备的几何参数、结构模态、外界激励和能量耗散。",
        "factors": ["真实摆的摆角过大时不再严格等时。", "空气阻力、轴摩擦和结构阻尼会降低并展宽共振峰。"],
        "resource": "mechanical",
    },
    "simple-harmonic-motion": {
        "first": "先确定平衡位置、正方向和初始运动方向，再从振幅、周期与初相建立运动方程",
        "principle": r"\[x=A\sin(\omega t+\varphi),\qquad v=\omega A\cos(\omega t+\varphi),\qquad a=-\omega^2x\]",
        "misconception": "只看位移大小而忽略速度方向，或把竖直弹簧相对平衡位置的位移直接当成弹簧实际形变量",
        "invariant": "理想简谐运动的状态由相位唯一确定；加速度始终与相对平衡位置的位移反向",
        "reality": "减振器、振动传感器与结构振动监测",
        "scene": "车辆悬架、建筑振动监测、扬声器和传感器都要测量振幅、频率、相位以及能量随时间的转化。",
        "mapping": "题目中的振子、弹簧和位移图像对应现实系统中的振动部件、等效刚度与传感器时序信号。",
        "factors": ["真实系统通常存在阻尼，振幅会逐渐衰减。", "大振幅、非线性弹性和外界驱动会使周期与波形偏离理想正弦。"],
        "resource": "mechanical",
    },
    "closed-circuit": {
        "first": "先标出电源电动势、内阻和外电路节点，再判断元件是否为纯电阻以及电容是否处于稳态",
        "principle": r"\[I=\frac{E}{R+r},\qquad U=E-Ir,\qquad EI=UI+I^2r\]",
        "misconception": "把非纯电阻元件直接套入 U²/P，或不区分优化对象便机械使用外阻等于内阻",
        "invariant": "闭合回路满足能量守恒；路端电压由总电流和内阻压降决定，最大功率条件取决于真正可调的部分",
        "reality": "电池供电、电动机驱动与电源管理",
        "scene": "电动车、电池充电、电机、水泵和电子设备都要在端电压、内耗、输出功率和效率之间权衡。",
        "mapping": "题目中的电动势和内阻对应电池开路电压与内部损耗，外阻或电机对应现实负载，电表与图线对应运行监测。",
        "factors": ["真实电池参数会随温度和荷电状态变化。", "电机反电动势和负载转矩会随转速变化。"],
        "resource": "work",
    },
    "dc-circuit": {
        "first": "先按节点重画等效电路，标出各支路电流，再判断串联、并联和电表量程条件",
        "principle": r"\[I=neSv,\qquad R=\rho\frac LS,\qquad U=IR\]",
        "misconception": "未重画等效电路便凭元件外观判断串并联，或把电动机等非纯电阻元件直接套入 U²/P",
        "invariant": "节点连接决定电路结构；稳恒电路满足电荷守恒与回路电压关系，电表满偏时表头电流固定",
        "reality": "电池管理、电流检测与仪表量程设计",
        "scene": "充电设备、汽车电路、传感器和万用表都需要控制支路电流、功率损耗和测量范围。",
        "mapping": "题目中的电源、电阻、表头与分流或分压电阻对应现实电路中的供电模块、负载和测量单元。",
        "factors": ["真实电源具有内阻。", "导体电阻会随温度变化，电表也会对被测电路产生负载效应。"],
        "resource": "vector",
    },
    "electrostatics-capacitor": {
        "first": "先判断导体是否接地、电容器是否接电源以及二极管是否导通，再锁定电势、电压或电荷量中的不变量",
        "principle": r"\[\vec E_{\mathrm{导体内}}=0,\qquad C=\frac{\varepsilon S}{d},\qquad Q=CU\]",
        "misconception": "把静电平衡导体内部总场为零误解成感应电荷附加场为零，或在恒压与恒荷条件之间直接套用同一结论",
        "invariant": "静电平衡由等势和内部零场约束；电容器的连接状态决定 U 或 Q 是否保持不变，几何和介质决定 C",
        "reality": "静电屏蔽、电容传感与高压除尘",
        "scene": "屏蔽腔体、电容式麦克风、指纹传感器、静电除尘器和充放电电路都通过边界条件控制电荷分布、电场与电流。",
        "mapping": "题目中的金属导体、极板、介质和开关分别对应现实装置的屏蔽外壳、传感电极、被测材料与电路连接状态。",
        "factors": ["真实电容器存在边缘场、漏电和寄生电容。", "空气湿度与尖端曲率会改变放电阈值。"],
        "resource": "vector",
    },
    "charged-particle-electric-field": {
        "first": "先判断电荷正负和电场方向，再把运动分成加速、偏转、离场或交变场等阶段",
        "principle": r"\[\vec F=q\vec E,\qquad qU=\Delta E_k,\qquad \vec v=\vec v_0+\frac{q\vec E}{m}t\]",
        "misconception": "把电场方向直接当成负电荷受力方向，或跨越电场变化阶段仍使用同一个匀变速方程",
        "invariant": "匀强电场中带电粒子受恒力；电场力功由电势差决定，分段边界处位置和速度保持连续",
        "reality": "示波器、粒子束控制与直线加速器",
        "scene": "示波管、电子束设备和粒子加速器利用电压控制带电粒子的速度、偏转方向和落点。",
        "mapping": "题目中的加速电压、偏转板和荧光屏分别对应粒子源、控制电极和探测面。",
        "factors": ["真实粒子束存在速度分散和空间电荷效应。", "极板边缘场会使理想匀强电场近似产生偏差。"],
        "resource": "vector",
    },
    "electric-field-potential": {
        "first": "先区分源电荷、试探电荷和研究点，再利用对称性选择场强叠加、受力平衡或能量方法",
        "principle": r"\[\vec E=\sum_i\vec E_i,\qquad \vec F=q\vec E,\qquad W_{AB}=-\Delta E_p\]",
        "misconception": "把场强方向与负电荷受力方向混同，或把电场线、运动轨迹和等势线当成同一曲线",
        "invariant": "源电荷与空间位置决定电场；场强按矢量叠加，电场力做功只由初末电势差决定",
        "reality": "静电除尘、带电粒子控制与高压设备",
        "scene": "静电除尘器、喷涂设备和粒子束装置利用非匀强电场控制带电颗粒的受力、轨迹和能量变化。",
        "mapping": "题目中的点电荷、场线、试探电荷和势能曲线分别对应电极布局、局部场方向、带电颗粒和能量测量结果。",
        "factors": ["真实空气可能发生电离和电荷泄漏。", "颗粒还会受到阻力、重力和碰撞影响。"],
        "resource": "vector",
    },
    "momentum-practice": {
        "first": "先按时间顺序拆分过程，为每一阶段重新选择系统并检查外力冲量",
        "principle": r"\[\vec I_{\mathrm{ext}}=\Delta\vec p,\qquad \sum\vec p_{\mathrm i}=\sum\vec p_{\mathrm f}\]",
        "misconception": "跨越碰撞、摩擦或断绳等阶段使用同一套守恒关系",
        "invariant": "系统边界和过程阶段决定可用规律；动量、能量、质心和约束条件需要分别核验",
        "reality": "碰撞试验、射流设备和可动机械系统",
        "scene": "碰撞台、风洞、水枪、可动轨道和摆锤装置都需要按阶段追踪冲量、动量交换与能量去向。",
        "mapping": "题目中的质点、载体、弹簧和流体分别对应试验物体、移动基座、储能元件和连续介质。",
        "factors": ["真实阻力和碰撞力随时间变化。", "装置的转动、形变和摩擦会引入额外能量通道。"],
        "resource": "work",
    },
    "collision-recoil": {
        "first": "先划分碰撞、相互作用和分离阶段，再为每一阶段选择系统并规定正方向",
        "principle": r"\[\vec I_{\mathrm{ext}}=\Delta\vec p,\qquad \sum\vec p_{\mathrm i}=\sum\vec p_{\mathrm f}\]",
        "misconception": "只检查动量守恒，不检查碰后动能是否增加以及两物体是否已经分离",
        "invariant": "短时作用中的总动量取决于外力冲量；机械能是否守恒和碰撞后的分离条件必须另行判断",
        "reality": "碰撞试验、反冲推进与缓冲设计",
        "scene": "车辆碰撞试验、牛顿摆、火箭喷气和枪炮反冲都通过测量碰撞前后速度来追踪动量交换与能量去向。",
        "mapping": "题目中的碰撞物体、可动载体和喷出质量对应现实中的试验小车、运载器与推进剂，速度变化对应冲量和反冲效果。",
        "factors": ["真实碰撞存在形变、转动和声热损耗。", "喷气与接触力通常随时间变化，不能只看峰值。"],
        "resource": "work",
    },
    "momentum-impulse": {
        "first": "先选研究对象或系统、规定正方向，再按方向检查外力冲量与初末动量",
        "principle": r"\[\vec I_{\mathrm{ext}}=\Delta\vec p,\qquad \vec I_{\mathrm{ext}}=0\Rightarrow\sum\vec p_{\mathrm i}=\sum\vec p_{\mathrm f}\]",
        "misconception": "只比较速度大小而忽略动量方向，或未检查外力冲量便直接套用动量守恒",
        "invariant": "动量关系始终取决于所选系统、方向与过程边界；内力只能交换系统内部各部分的动量",
        "reality": "碰撞缓冲、火箭推进与流体冲击",
        "scene": "安全气囊通过延长碰撞时间降低平均冲击力，推进器和射流装置则依靠持续喷出质量形成反向推力。",
        "mapping": "题目中的碰撞时间、速度变化和连续流分别对应现实中的缓冲过程、动量交换与单位时间质量输运。",
        "factors": ["真实碰撞会伴随形变、声和热损耗。", "连续流速度与密度可能随截面和时间变化。"],
        "resource": "work",
    },
    "particle-motion": {
        "first": "先确定参考系和约束，再用位置、速度和加速度连接全过程",
        "principle": r"\[\vec v=\frac{d\vec r}{dt},\qquad \vec a=\frac{d\vec v}{dt}\]",
        "misconception": "只看轨迹形状而忽略速度和加速度的矢量方向",
        "invariant": "同一参考系中，位置对时间的变化依次决定速度和加速度",
        "reality": "运动追踪与轨迹规划",
        "scene": "运动追踪系统由连续位置数据重建速度和加速度，用于预测后续轨迹。",
        "mapping": "题目中的质点、轨迹和时间对应现实中的运动目标、定位数据和采样时刻。",
        "factors": ["真实测量含采样误差。", "阻力会改变理想运动规律。"],
        "resource": "vector",
    },
    "force-motion": {
        "first": "先隔离研究对象并选参考系，再沿合适方向列动力学方程",
        "principle": r"\[\sum\vec F=m\vec a\]",
        "misconception": "把相互作用力同时画在同一个研究对象上",
        "invariant": "研究对象的加速度由它所受全部外力的矢量和决定",
        "reality": "车辆动力学与结构载荷",
        "scene": "车辆控制系统根据驱动力、阻力和接触力预测加速度与安全边界。",
        "mapping": "题目中的物体和约束对应现实中的部件、接触面与连接结构。",
        "factors": ["真实摩擦随状态变化。", "结构可能发生弹性形变。"],
        "resource": "vector",
    },
    "energy-momentum": {
        "first": "先选系统和过程边界，再分别检查能量与动量关系的适用条件",
        "principle": r"\[W_{合}=\Delta E_k,\qquad \vec I=\Delta\vec p\]",
        "misconception": "默认任意过程都同时满足机械能守恒和动量守恒",
        "invariant": "守恒关系取决于系统边界、外力功和外力冲量",
        "reality": "碰撞防护与能量回收",
        "scene": "车辆缓冲结构和储能装置都需要追踪动量交换与能量去向。",
        "mapping": "题目中的系统边界对应现实装置的受力范围，初末状态对应测量时刻。",
        "factors": ["真实碰撞伴随形变和声热损耗。", "外界冲量可能不可忽略。"],
        "resource": "work",
    },
    "angular-momentum": {
        "first": "先选取矩心，判断外力矩，再研究角动量是否守恒",
        "principle": r"\[\vec\tau=\frac{d\vec L}{dt}\]",
        "misconception": "只要物体转动就默认角动量守恒",
        "invariant": "关于所选矩心的角动量变化率等于外力矩",
        "reality": "姿态控制与旋转机械",
        "scene": "航天器和旋转设备通过控制外力矩改变角动量与姿态。",
        "mapping": "题目中的转轴、力矩和角动量对应真实系统的旋转中心、执行器和转动状态。",
        "factors": ["轴承摩擦会产生外力矩。", "真实物体质量分布可能变化。"],
        "resource": "circular",
    },
    "static-equilibrium": {
        "first": "先隔离对象，再同时检查合力和合力矩是否为零",
        "principle": r"\[\sum\vec F=0,\qquad \sum\tau=0\]",
        "misconception": "只列合力平衡而遗漏转动平衡",
        "invariant": "静力平衡要求平动与转动两个层面均无加速度",
        "reality": "桥梁、索具与支承结构",
        "scene": "桥梁节点和吊装索具通过力与力矩平衡承受静载荷。",
        "mapping": "题目中的绳、杆和接触面对应现实结构的索件、构件和支座。",
        "factors": ["真实构件存在自重与形变。", "载荷可能缓慢变化。"],
        "resource": "vector",
    },
    "rigid-body": {
        "first": "把质心平动与绕质心转动分开列式，再加入滚动或接触约束",
        "principle": r"\[\sum\vec F=M\vec a_C,\qquad \sum\tau_C=I_C\alpha\]",
        "misconception": "只用质点模型而忽略转动惯量和力矩",
        "invariant": "刚体运动可分解为质心平动与绕质心转动",
        "reality": "车辆车轮与旋转机构",
        "scene": "车轮、飞轮和机械臂同时具有整体平动与绕轴转动。",
        "mapping": "题目中的刚体、质心和转轴对应真实部件的质量中心与运动副。",
        "factors": ["真实刚体会发生微小形变。", "滚动接触可能出现滑动。"],
        "resource": "circular",
    },
    "oscillation-wave": {
        "first": "先找平衡位置与回复力，再确定周期、相位及耦合条件",
        "principle": r"\[\ddot x+\omega^2x=0\]",
        "misconception": "看到周期运动就直接认定为简谐运动",
        "invariant": "线性回复力附近的运动由固有频率和初始条件决定",
        "reality": "减振器、乐器与声波传播",
        "scene": "建筑减振、机械隔振和声学系统都利用振动模态与波的传播规律。",
        "mapping": "题目中的振子、弹簧和介质对应现实中的振动部件、耦合元件与传播介质。",
        "factors": ["真实系统存在阻尼。", "大振幅时回复力可能非线性。"],
        "resource": "spring",
    },
})


RESOURCES = {
    "vector": {
        "platform": "PhET",
        "kind": "交互模拟",
        "title": "向量相加",
        "url": "https://phet.colorado.edu/zh_CN/simulations/vector-addition",
    },
    "circular": {
        "platform": "OpenStax",
        "kind": "开放教材（英文）",
        "title": "向心力与牛顿第二定律",
        "url": "https://openstax.org/books/university-physics-volume-1/pages/6-3-centripetal-force",
    },
    "work": {
        "platform": "OpenStax",
        "kind": "开放教材（英文）",
        "title": "功率、功与动能定理",
        "url": "https://openstax.org/books/physics/pages/9-1-work-power-and-the-work-energy-theorem",
    },
    "mechanical": {
        "platform": "OpenStax",
        "kind": "开放教材（英文）",
        "title": "机械能、摩擦与能量转化",
        "url": "https://openstax.org/books/physics/pages/9-2-mechanical-energy-and-conservation-of-energy",
    },
    "spring": {
        "platform": "PhET",
        "kind": "交互模拟",
        "title": "质量和弹簧",
        "url": "https://phet.colorado.edu/zh_CN/simulations/masses-and-springs",
    },
    "gravity": {
        "platform": "PhET",
        "kind": "交互模拟",
        "title": "万有引力实验",
        "url": "https://phet.colorado.edu/zh_CN/simulations/gravity-force-lab",
    },
    "orbit": {
        "platform": "OpenStax",
        "kind": "开放教材（英文）",
        "title": "卫星轨道与机械能",
        "url": "https://openstax.org/books/university-physics-volume-1/pages/13-4-satellite-orbits-and-energy",
    },
    "track": {
        "platform": "The Physics Classroom",
        "kind": "交互模型（英文）",
        "title": "过山车模型：圆弧、能量与摩擦",
        "url": "https://www.physicsclassroom.com/interactive/work-and-energy/roller-coaster-model",
    },
}

VIDEO_BACKFILL_CHAPTERS = {
    "力学基础",
    "功和功率",
    "必修一结业测试",
    "竖直上抛运动",
    "曲线运动",
    "万有引力与宇宙航行",
    "动能定理",
    "平抛运动",
    "功能关系",
    "机械能守恒定律",
    "行星运动与变轨等问题",
    "圆周运动日常",
    "圆周运动",
}
VIDEO_KINDS = {"现实录像", "实验演示", "动画解释", "课程讲解"}

VIDEOS_BY_FAMILY = {
    "spring-force-reading": {
        "title": "探究弹力和弹簧伸长之间的关系：胡克定律实验",
        "url": "https://www.bilibili.com/video/BV165411G7Vr/",
        "watchFor": "观察弹簧形变量如何转化为测力计读数，并辨认弹性限度。",
    },
    "spring-series-equilibrium": {
        "title": "探究弹力和弹簧伸长之间的关系：胡克定律实验",
        "url": "https://www.bilibili.com/video/BV165411G7Vr/",
        "watchFor": "先确认单根弹簧的劲度系数，再思考串联时各弹簧弹力和形变量的关系。",
    },
    "contact-force-equilibrium": {
        "title": "动态平衡：动态三角形",
        "url": "https://www.bilibili.com/video/BV1yt41197oE/",
        "watchFor": "暂停画出同一研究对象的受力图，观察约束方向变化时平衡力如何改变。",
    },
    "force-experiment-methods": {
        "title": "高中物理实验系统课",
        "url": "https://www.bilibili.com/video/BV1yx4y1a7Wh/",
        "watchFor": "重点辨认放大、转换、控制变量和理想化等实验方法分别解决什么测量困难。",
    },
    "constant-force-work": {
        "title": "功的概念、功率与机车启动",
        "url": "https://www.bilibili.com/video/BV1J4411i76E/",
        "watchFor": "判断力与位移的夹角，并核对正功、负功和不做功的条件。",
    },
    "moving-support-work": {
        "title": "功和功率",
        "url": "https://www.bilibili.com/video/BV1uE421w7u1/",
        "watchFor": "研究对象改变时重新确认作用点的对地位移，不把相对位移误作做功位移。",
    },
    "conveyor-work": {
        "title": "传送带摩擦力分析：动画演示",
        "url": "https://www.bilibili.com/video/BV1LL411j7r7/",
        "watchFor": "区分物体对地位移、传送带位移和接触面的相对滑动路程。",
    },
    "variable-direction-work": {
        "title": "功和功率",
        "url": "https://www.bilibili.com/video/BV1uE421w7u1/",
        "watchFor": "把过程分成足够小的位移段，观察力与瞬时位移夹角变化对功的影响。",
    },
    "variable-force-work": {
        "title": "功和功率",
        "url": "https://www.bilibili.com/video/BV1uE421w7u1/",
        "watchFor": "关注变力功为何不能直接用末态力乘总位移，以及图像面积的物理意义。",
    },
    "power-velocity": {
        "title": "功率",
        "url": "https://www.bilibili.com/video/BV1XhkzYVEZ5/",
        "watchFor": "从瞬时功率关系出发，比较力、速度与夹角改变时功率怎样变化。",
    },
    "vehicle-power": {
        "title": "机车启动：恒定功率与恒定加速度",
        "url": "https://www.bilibili.com/video/BV1LBGRzFE5g/",
        "watchFor": "对照恒加速度和恒功率两个阶段，找出牵引力、速度与加速度的转折点。",
    },
    "motion-quantity-concepts": {
        "title": "质点与参考系",
        "url": "https://www.bilibili.com/video/BV1Lz42197T1/",
        "watchFor": "结合实际运动情境区分质点、路程、位移、平均速度和瞬时速度。",
    },
    "uniform-motion-graphs": {
        "title": "三种运动图像的比较",
        "url": "https://www.bilibili.com/video/BV1nr4y1p7yN/",
        "watchFor": "分别读出横纵轴、斜率和面积含义，不把轨迹形状与运动图像形状混淆。",
    },
    "quasistatic-equilibrium": {
        "title": "动态平衡：动态三角形",
        "url": "https://www.bilibili.com/video/BV1yt41197oE/",
        "watchFor": "把缓慢变化过程看成连续平衡状态，追踪各力方向和大小的变化。",
    },
    "multi-rope-equilibrium": {
        "title": "轻绳模型：活结与死结",
        "url": "https://www.bilibili.com/video/BV1kt4y1i7YD/",
        "watchFor": "先判断绳结类型和同绳张力关系，再用力的矢量平衡分析结点。",
    },
    "equivalent-gravity": {
        "title": "超重和失重实验",
        "url": "https://www.bilibili.com/video/BV1vp4y1e7Lq?p=1",
        "watchFor": "比较不同加速度状态下的视重变化，并尝试用非惯性系中的等效重力方向解释。",
    },
    "overweight-force-graph": {
        "title": "超重和失重实验",
        "url": "https://www.bilibili.com/video/BV1vp4y1e7Lq?p=1",
        "watchFor": "把测力传感器读数的变化与人体加速度方向逐段对应。",
    },
    "friction-relative-motion": {
        "title": "传送带摩擦力分析：动画演示",
        "url": "https://www.bilibili.com/video/BV1LL411j7r7/",
        "watchFor": "先判断接触面间的相对运动趋势，再确定摩擦力方向和相对位移。",
    },
    "incline-equal-time": {
        "title": "光滑斜面与等时圆",
        "url": "https://www.bilibili.com/video/BV1LiHvzwEDv/",
        "watchFor": "从圆的弦长和沿斜面加速度同时入手，观察倾角为何会在时间表达式中抵消。",
    },
    "pursuit-braking": {
        "title": "追击相遇问题",
        "url": "https://www.bilibili.com/video/BV1aK4y1Y7Tb/",
        "watchFor": "统一时间轴，画出相对距离随时间的变化并检查最小间距或相遇条件。",
    },
    "vertical-multistage": {
        "title": "火箭运动",
        "url": "https://www.bilibili.com/video/BV1ob411z7UZ/",
        "watchFor": "按动力、惯性上升和下落等阶段切分时间，并在阶段边界传递位置与速度。",
    },
    "same-acceleration-relative": {
        "title": "竖直上抛：基础篇",
        "url": "https://www.bilibili.com/video/BV1Ge411L7hQ/",
        "watchFor": "比较两个物体具有相同重力加速度时，相对加速度和相对速度怎样变化。",
    },
    "curve-concepts": {
        "title": "曲线运动、运动的合成与分解",
        "url": "https://www.bilibili.com/video/BV1Mh4y1y7sW/",
        "watchFor": "观察瞬时速度的切线方向，并根据速度方向或大小的变化判断加速度。",
    },
    "vector-motion-composition": {
        "title": "运动的合成与分解",
        "url": "https://www.bilibili.com/video/BV1Mh4y1y7sW/",
        "watchFor": "统一参考系和时间，把二维运动拆成两个方向的分运动后再进行矢量合成。",
    },
    "relative-velocity": {
        "title": "变换参考系与相对速度",
        "url": "https://www.bilibili.com/video/BV1Mh4y1y7sW/",
        "watchFor": "明确观察者和研究对象，检查相对速度的矢量减法方向。",
    },
    "constraint-velocity": {
        "title": "绳、杆末端的关联速度",
        "url": "https://www.bilibili.com/video/BV1Mh4y1y7sW/",
        "watchFor": "把端点速度投影到绳长或杆长约束方向，找出必须相等的速度分量。",
    },
    "river-basic": {
        "title": "小船渡河：时间最短与距离最短",
        "url": "https://www.bilibili.com/video/BV1Mh4y1y7sW/",
        "watchFor": "区分船对水、水对岸和船对岸三种速度，观察航向与航迹的差别。",
    },
    "river-optimal": {
        "title": "小船渡河：时间最短与距离最短",
        "url": "https://www.bilibili.com/video/BV1Mh4y1y7sW/",
        "watchFor": "分别建立最短时间和最短航程的目标，检查船速与水速的临界关系。",
    },
    "circular-force": {
        "title": "圆周运动受力与转弯模型",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "沿半径方向列合力，不把向心力画成独立的新作用力。",
    },
    "circular-transmission": {
        "title": "圆周运动的传动问题",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "区分同轴角速度相同与皮带接触点线速度相同两类约束。",
    },
    "horizontal-circle-critical": {
        "title": "圆盘、转弯与圆周运动临界",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "先找径向合力的最大值，再由静摩擦或绳力边界确定临界速度。",
    },
    "vertical-circle-critical": {
        "title": "竖直圆周运动",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "在最高点、最低点分别列径向方程，并检查绳、杆或轨道的约束差异。",
    },
    "moving-platform-projectile": {
        "title": "平抛运动与运动载体投弹",
        "url": "https://www.bilibili.com/video/BV1xz411i78C/",
        "watchFor": "保留释放瞬间的水平速度，比较不同释放时刻的共同运动时间。",
    },
    "circle-projectile-transition": {
        "title": "圆周运动断约束后的抛体",
        "url": "https://www.bilibili.com/video/BV1k44y1V73n/",
        "watchFor": "先由圆周阶段求脱离点速度，再把该速度作为抛体阶段的初速度。",
    },
    "projectile-basics": {
        "title": "平抛运动基础与研究方法",
        "url": "https://www.bilibili.com/video/BV1724y1E7CT/",
        "watchFor": "用同一时间连接水平匀速和竖直自由落体两个分运动。",
    },
    "projectile-incline": {
        "title": "与斜面、圆弧面有关的平抛",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "把落点坐标同时代入平抛方程和斜面几何方程，辨认位移角与速度角。",
    },
    "projectile-circle": {
        "title": "与斜面、圆弧面有关的平抛",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "用圆的几何方程约束落点，再结合平抛参数方程消去时间。",
    },
    "projectile-barrier-target": {
        "title": "平抛临界、越障与靶面命中",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "把障碍物边缘转化为轨迹刚好通过的临界点，并继续检查最终落点。",
    },
    "projectile-window": {
        "title": "平抛临界与有限区域穿越",
        "url": "https://www.bilibili.com/video/BV1cz421B78U/",
        "watchFor": "分别计算进入和离开窗口边界的时刻，用不等式确定允许的初速度范围。",
    },
    "projectile-bounce": {
        "title": "平抛运动的分段建模",
        "url": "https://www.bilibili.com/video/BV1724y1E7CT/",
        "watchFor": "在碰撞时刻结束第一段运动，再按碰撞后的速度分量建立下一段抛体方程。",
    },
    "projectile-fluid-jet": {
        "title": "平抛运动基础与生活中的水平射流",
        "url": "https://www.bilibili.com/video/BV1724y1E7CT/",
        "watchFor": "把流出小孔的液滴视为连续平抛质点，联系出口速度、落差与水平射程。",
    },
    "oblique-projectile-target": {
        "title": "斜抛运动",
        "url": "https://www.bilibili.com/video/BV1oB42167Au/",
        "watchFor": "把初速度分解为水平和竖直分量，用到达目标的同一时刻联立坐标条件。",
    },
    "kepler-orbit-law": {
        "title": "开普勒三定律",
        "url": "https://www.bilibili.com/video/BV1vv411e7QZ/",
        "watchFor": "区分椭圆焦点、面积定律和周期半长轴关系，并判断近日点与远日点速度。",
    },
    "orbit-parameter-inference": {
        "title": "万有引力与天体参数反演",
        "url": "https://www.bilibili.com/video/BV1XJZrYWEQQ/",
        "watchFor": "从轨道半径和周期建立向心力方程，判断能反推出中心天体的哪些参数。",
    },
    "rotation-surface-gravity": {
        "title": "万有引力与自转条件下的视重",
        "url": "https://www.bilibili.com/video/BV1vv411e7QZ/",
        "watchFor": "把引力分成支持力与自转向心力，检查赤道处临界失重条件。",
    },
    "shell-gravity-field": {
        "title": "球壳的万有引力",
        "url": "https://www.bilibili.com/video/BV19t411k72n/",
        "watchFor": "比较球壳内、球壳外和均匀球体内部的引力规律，不直接套用质点反平方公式。",
    },
    "surface-gravity-throw": {
        "title": "万有引力、星球重力与黄金代换",
        "url": "https://www.bilibili.com/video/BV1XJZrYWEQQ/",
        "watchFor": "先由星球参数确定表面重力加速度，再分析近地竖直抛体运动。",
    },
    "hohmann-transfer": {
        "title": "卫星变轨与转移椭圆",
        "url": "https://www.bilibili.com/video/BV1vv411e7QZ/",
        "watchFor": "在点火点比较变轨前后速度，确认新椭圆轨道必须经过点火位置。",
    },
    "conveyor-energy-cycle": {
        "title": "传送带问题与能量分析",
        "url": "https://www.bilibili.com/video/BV1w6QVYyEiX/",
        "watchFor": "逐段判断相对运动和摩擦方向，再分别统计机械能变化与摩擦生热。",
    },
    "cross-conveyor": {
        "title": "传送带问题与相对运动",
        "url": "https://www.bilibili.com/video/BV1w6QVYyEiX/",
        "watchFor": "分方向处理速度变化，先判断相对速度再确定摩擦加速度。",
    },
    "spring-work-energy": {
        "title": "动能定理、变力做功与弹簧能量",
        "url": "https://www.bilibili.com/video/BV1k44y1V73n/",
        "watchFor": "用弹力功或弹性势能变化处理变力，不用末态弹力直接乘位移。",
    },
    "track-energy-projectile": {
        "title": "动能定理与竖直圆、多过程问题",
        "url": "https://www.bilibili.com/video/BV1k44y1V73n/",
        "watchFor": "分开处理轨道、临界和离轨后抛体阶段，并在连接点传递速度。",
    },
    "dissipative-energy-graph": {
        "title": "动能定理处理变力与能量图像",
        "url": "https://www.bilibili.com/video/BV1k44y1V73n/",
        "watchFor": "由图像斜率或面积识别变力做功，再连接到动能随位移的变化。",
    },
    "kinetic-theorem-basic": {
        "title": "动能与动能定理",
        "url": "https://www.bilibili.com/video/BV1k44y1V73n/",
        "watchFor": "先逐一判断各力做功，再用合力总功连接初末动能。",
    },
    "work-friction-roundtrip": {
        "title": "动能定理：往返运动解题思路",
        "url": "https://www.bilibili.com/video/BV1D4411i7Ya/",
        "watchFor": "分清重力功的路径无关性和摩擦功的路程相关性，完整统计往返总路程。",
    },
    "collision-composite": {
        "title": "碰撞、多过程运动与能量转化",
        "url": "https://www.bilibili.com/video/BV1D4411i7Ya/",
        "watchFor": "把碰撞前、碰撞瞬间和碰撞后分段，分别判断动量与机械能的适用条件。",
    },
    "spring-dissipation": {
        "title": "弹簧系统、摩擦与能量守恒",
        "url": "https://www.bilibili.com/video/BV1k44y1V73n/",
        "watchFor": "把弹簧纳入系统，用弹性势能变化和摩擦生热共同核对能量去向。",
    },
    "friction-system-energy": {
        "title": "摩擦力做功与系统能量",
        "url": "https://www.bilibili.com/video/BV1w6QVYyEiX/",
        "watchFor": "分别统计摩擦力对各物体的功，并用相对路程计算系统增加的内能。",
    },
    "road-power-optimization": {
        "title": "功率、速度与圆周运动约束",
        "url": "https://www.bilibili.com/video/BV1XhkzYVEZ5/",
        "watchFor": "把功率关系与弯道速度上限同时列出，区分动力约束和转弯安全约束。",
    },
    "rigid-body-rotation": {
        "title": "系统机械能守恒与刚性连接体",
        "url": "https://www.bilibili.com/video/BV1cCQVYkEgA/",
        "watchFor": "先用刚体约束确定各点角速度关系，再把所有物体的动能和势能纳入同一系统。",
    },
    "rod-sliders": {
        "title": "轻杆连接体的关联速度与系统机械能",
        "url": "https://www.bilibili.com/video/BV1984y1d7sc/",
        "watchFor": "沿杆方向投影两端速度，先满足长度约束，再列系统机械能关系。",
    },
    "rope-slider": {
        "title": "轻绳连接体的关联速度与系统机械能",
        "url": "https://www.bilibili.com/video/BV1984y1d7sc/",
        "watchFor": "由绳长不变确定两物体速度关系，并检查绳是否始终绷紧。",
    },
    "rope-spring-linkage": {
        "title": "绳、弹簧连接系统的机械能",
        "url": "https://www.bilibili.com/video/BV1cCQVYkEgA/",
        "watchFor": "同时追踪绳长约束和弹簧形变量，把弹性势能计入系统总机械能。",
    },
    "conservation-condition": {
        "title": "机械能守恒的条件与全部考点",
        "url": "https://www.bilibili.com/video/BV1YTLRzcEMu/",
        "watchFor": "先选系统，再检查是否只有重力或弹力等保守力做功。",
    },
    "continuous-body": {
        "title": "系统机械能守恒",
        "url": "https://www.bilibili.com/video/BV1cCQVYkEgA/",
        "watchFor": "用整体质心高度表示连续体重力势能，并保持质量分布与速度约束一致。",
    },
    "vertical-energy": {
        "title": "机械能守恒：重力势能与动能转化",
        "url": "https://www.bilibili.com/video/BV1Gp4y1b7KM/",
        "watchFor": "选定参考面后比较初末动能和重力势能，不让参考面选择影响势能差。",
    },
    "spring-compression": {
        "title": "机械能守恒：动能与弹性势能转化",
        "url": "https://www.bilibili.com/video/BV1Gp4y1b7KM/",
        "watchFor": "在接触弹簧前后分段，找出最大压缩时速度或支持力的条件。",
    },
    "spring-friction-buffer": {
        "title": "弹簧缓冲、摩擦与能量分析",
        "url": "https://www.bilibili.com/video/BV1k44y1V73n/",
        "watchFor": "把初始机械能分配到弹性势能和摩擦生热，检查停止位置是否唯一。",
    },
    "spring-launch": {
        "title": "弹簧弹射与系统机械能守恒",
        "url": "https://www.bilibili.com/video/BV1cCQVYkEgA/",
        "watchFor": "在分离条件出现前使用共同运动约束，分离后分别处理各物体。",
    },
    "spring-separation-graph": {
        "title": "弹簧能量与分离图像",
        "url": "https://www.bilibili.com/video/BV1YTLRzcEMu/",
        "watchFor": "把图像上的动能、势能极值与弹簧原长、最大形变和分离时刻对应。",
    },
    "track-projectile": {
        "title": "机械能守恒、圆弧轨道与离轨抛体",
        "url": "https://www.bilibili.com/video/BV1YTLRzcEMu/",
        "watchFor": "先用机械能求离轨速度，再检查支持力条件并进入抛体阶段。",
    },
    "mechanical-energy-change": {
        "title": "非保守力做功与机械能变化",
        "url": "https://www.bilibili.com/video/BV1YTLRzcEMu/",
        "watchFor": "明确系统边界，用非保守力总功判断机械能增加或减少。",
    },
    "power-energy": {
        "title": "功率与机械能变化",
        "url": "https://www.bilibili.com/video/BV1XhkzYVEZ5/",
        "watchFor": "把功率对时间的积累转化为功，再与机械能变化和阻力耗散平衡。",
    },
    "compact-object-critical": {
        "title": "万有引力、逃逸速度与致密天体",
        "url": "https://www.bilibili.com/video/BV1XJZrYWEQQ/",
        "watchFor": "从引力提供向心力或逃逸能量出发，检查致密天体半径与临界速度。",
    },
    "satellite-comparison": {
        "title": "高低轨卫星与轨道参数比较",
        "url": "https://www.bilibili.com/video/BV19t411k72n/",
        "watchFor": "随轨道半径变化依次比较线速度、角速度、周期和机械能。",
    },
    "satellite-coverage": {
        "title": "卫星追及、覆盖与地面观测",
        "url": "https://www.bilibili.com/video/BV1vv411e7QZ/",
        "watchFor": "把卫星角速度与天体自转角速度作差，再结合视线几何确定窗口或覆盖范围。",
    },
    "multi-star-dynamics": {
        "title": "双星与多星圆周运动",
        "url": "https://www.bilibili.com/video/BV1XJZrYWEQQ/",
        "watchFor": "先确定共同质心和相同角速度，再分别对每颗星列万有引力与向心力关系。",
    },
    "elliptic-orbit-energy": {
        "title": "椭圆轨道、速度与机械能",
        "url": "https://www.bilibili.com/video/BV1vv411e7QZ/",
        "watchFor": "比较近日点和远日点的速度、引力势能与总机械能，区分轨道内变化和轨道间比较。",
    },
    "centrifuge-density": {
        "title": "圆周运动与离心机模型",
        "url": "https://www.bilibili.com/video/BV1GY411n7BX/",
        "watchFor": "在旋转参考下比较不同密度物质所需的向心力及其径向分层趋势。",
    },
    "rotating-target-timing": {
        "title": "圆周运动中的旋转目标与周期计时",
        "url": "https://www.bilibili.com/video/av92502098/",
        "watchFor": "把直线穿越时间与转动物体的角位移、周期和孔位重复条件联立。",
    },
}


def curated_video(problem: dict) -> dict | None:
    if problem.get("chapter") not in VIDEO_BACKFILL_CHAPTERS:
        return None
    family_id = problem.get("taxonomy", {}).get("familyId")
    video = VIDEOS_BY_FAMILY.get(family_id)
    if not video:
        return None
    result = {
        "platform": "哔哩哔哩",
        **copy.deepcopy(video),
        "kind": classify_video(video),
        "matchReason": (
            f"视频直接覆盖“{problem['taxonomy']['familyName']}”题族的核心建模关系，"
            "观看时可把演示中的研究对象、受力或运动阶段逐一对应到当前题目。"
        ),
    }
    return result


def classify_video(video: dict) -> str:
    title = str(video.get("title") or "")
    if re.search(r"实拍|慢动作|现场|纪录片|事故|比赛录像|发射直播|自动分拣机", title):
        return "现实录像"
    if re.search(r"动画|仿真|模拟|GeoGebra|可视化", title, re.I):
        return "动画解释"
    if re.search(r"实验|演示", title):
        return "实验演示"
    return "课程讲解"


def normalize_video_kinds(problem: dict) -> None:
    videos = problem.get("realLifeCase", {}).get("videos", [])
    if not isinstance(videos, list):
        return
    for video in videos:
        if isinstance(video, dict):
            video["kind"] = classify_video(video)


def load_problem(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def problem_paths() -> list[Path]:
    return sorted(
        path for path in PROBLEM_DIR.glob("*.json")
        if path.name != "index.json"
        and not any(path.stem.startswith(prefix) for prefix in LEARNING_CONTENT_EXCLUDED_PREFIXES)
    )


def visible_problem_ids() -> set[str]:
    html = HTML_PATH.read_text(encoding="utf-8")
    return {
        scene_id
        for scene_id in re.findall(r'data-scene="([^"]+)"', html)
        if scene_id not in {"home", "summerExam"}
    }


def learning_path_item(problem: dict) -> dict:
    taxonomy = problem["taxonomy"]
    return {
        "id": problem["id"],
        "title": problem["title"],
        "chapter": problem["chapter"],
        "difficulty": taxonomy["difficulty"],
        "variantLevel": taxonomy["variantLevel"],
        "role": taxonomy["role"],
    }


def family_training_task(problem: dict, level: str, formula: str) -> dict:
    taxonomy = problem["taxonomy"]
    skills = taxonomy.get("skills", [])
    primary = skills[0] if skills else taxonomy["familyName"]
    secondary = skills[1] if len(skills) > 1 else "适用条件"
    definitions = {
        "L0": {
            "label": "概念识别",
            "difficulty": 1,
            "goal": f"辨认“{primary}”涉及的研究对象、方向和基本物理量。",
            "task": f"不计算，指出题面中决定“{primary}”的条件，并说明公式中每个量的物理意义。",
        },
        "L1": {
            "label": "直接建模",
            "difficulty": 2,
            "goal": f"在单一过程中直接调用“{taxonomy['familyName']}”的主关系。",
            "task": f"保留原模型，只给一组完整条件；先写 {formula}，再说明“{secondary}”如何进入方程。",
        },
        "L2": {
            "label": "条件变化",
            "difficulty": 3,
            "goal": f"判断参数或表示方式变化后，哪些关系保持不变。",
            "task": f"改变一个关键条件，比较变化前后的趋势、临界值或图像特征，并重新检查“{secondary}”。",
        },
        "L3": {
            "label": "综合迁移",
            "difficulty": 5,
            "goal": f"在多阶段或跨知识点情境中识别并复用该题族。",
            "task": f"把过程分段，并把“{primary}”与另一条物理规律联立；说明分段点及最终边界检查。",
        },
    }
    result = definitions[level]
    result["variantLevel"] = level
    result["virtual"] = True
    result["check"] = {
        "L0": f"能说清“{primary}”的对象、方向、量纲和适用条件。",
        "L1": f"能先写出 {formula}，再代入条件并得到量纲正确的结果。",
        "L2": f"能区分保持不变的模型关系与必须重算的“{secondary}”。",
        "L3": "能正确分段、说明每段所用规律，并在连接处检查状态连续性与临界边界。",
    }[level]
    return result


def build_learning_paths(problems: list[dict]) -> dict[str, dict]:
    visible_ids = visible_problem_ids()
    by_family: dict[str, list[dict]] = {}
    for problem in problems:
        taxonomy = problem.get("taxonomy", {})
        family_id = taxonomy.get("familyId")
        if problem.get("id") in visible_ids and family_id:
            by_family.setdefault(family_id, []).append(problem)
    result = {}
    level_rank = {"L0": 0, "L1": 1, "L2": 2, "L3": 3}
    for family_id, family in by_family.items():
        mother = next(
            (candidate for candidate in family if candidate["taxonomy"].get("role") == "母题"),
            min(
                family,
                key=lambda item: (
                    int(item["taxonomy"]["difficulty"]),
                    level_rank.get(item["taxonomy"]["variantLevel"], 0),
                    item["id"],
                ),
            ),
        )
        mother_taxonomy = mother["taxonomy"]
        mother_formula = problem_formula(mother, MODEL_PROFILES[mother_taxonomy["modelId"]])
        mother_mistakes = [
            mistake
            for step in mother.get("steps", [])
            if isinstance(step, dict)
            for mistake in step.get("commonMistakes", [])
        ]
        levels = {"L0": [], "L1": [], "L2": [], "L3": []}
        for candidate in family:
            levels[candidate["taxonomy"]["variantLevel"]].append(candidate)
        for problem in family:
            taxonomy = problem["taxonomy"]
            current_rank = (
                int(taxonomy["difficulty"]),
                level_rank.get(taxonomy["variantLevel"], 0),
            )
            lower = []
            higher = []
            peers = []
            for candidate in family:
                if candidate["id"] == problem["id"]:
                    continue
                candidate_taxonomy = candidate["taxonomy"]
                candidate_rank = (
                    int(candidate_taxonomy["difficulty"]),
                    level_rank.get(candidate_taxonomy["variantLevel"], 0),
                )
                if candidate_rank < current_rank:
                    lower.append((candidate_rank, candidate))
                elif candidate_rank > current_rank:
                    higher.append((candidate_rank, candidate))
                else:
                    peers.append(candidate)
            path = {
                "familyId": family_id,
                "familyName": taxonomy["familyName"],
                "currentDifficulty": taxonomy["difficulty"],
                "currentLevel": taxonomy["variantLevel"],
                "mother": learning_path_item(mother),
                "familyFocus": {
                    "observe": (mother_taxonomy.get("skills") or [taxonomy["familyName"]])[0],
                    "misconception": mother_mistakes[0] if mother_mistakes else MODEL_PROFILES[taxonomy["modelId"]]["misconception"],
                    "invariant": MODEL_PROFILES[taxonomy["modelId"]]["invariant"],
                    "formula": mother_formula,
                },
                "levels": [],
            }
            if lower:
                path["foundation"] = learning_path_item(max(lower, key=lambda item: (item[0], item[1]["id"]))[1])
            if peers:
                path["peer"] = learning_path_item(sorted(peers, key=lambda item: item["id"])[0])
            if higher:
                path["challenge"] = learning_path_item(min(higher, key=lambda item: (item[0], item[1]["id"]))[1])
            formula = problem_formula(problem, MODEL_PROFILES[taxonomy["modelId"]])
            for level in ("L0", "L1", "L2", "L3"):
                candidates = sorted(
                    levels[level],
                    key=lambda item: (int(item["taxonomy"]["difficulty"]), item["id"]),
                )
                if candidates:
                    level_item = learning_path_item(candidates[0])
                    level_item["virtual"] = False
                    level_item["label"] = {
                        "L0": "概念识别",
                        "L1": "直接建模",
                        "L2": "条件变化",
                        "L3": "综合迁移",
                    }[level]
                else:
                    level_item = family_training_task(problem, level, formula)
                path["levels"].append(level_item)
            result[problem["id"]] = path
    return result


def animation_preset(problem: dict, progress: float, use_high_value: bool) -> dict | None:
    animation = problem.get("animation", {})
    if animation.get("enabled") is not True or animation.get("type") in {None, "none"}:
        return None
    params = animation.get("params", {})
    if isinstance(params, dict):
        param_entries = params.items()
    elif isinstance(params, list):
        param_entries = (
            (definition.get("key"), definition)
            for definition in params
            if isinstance(definition, dict)
        )
    else:
        param_entries = ()
    selected = {}
    for key, definition in param_entries:
        if not isinstance(key, str) or not key:
            continue
        if not isinstance(definition, dict):
            continue
        value = definition.get("max") if use_high_value else definition.get("value")
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            selected[key] = value
            break
    taxonomy = problem["taxonomy"]
    return {
        "params": selected,
        "progress": progress,
        "play": progress < 0.5,
        "caption": (
            f"已切换到“{taxonomy['familyName']}”的"
            f"{'条件变化' if use_high_value else '起始观察'}状态，请核对动画与图表中的关键量。"
        ),
    }


def problem_formula(problem: dict, profile: dict) -> str:
    analysis = problem.get("analysis", {})
    candidates = []
    if isinstance(analysis, dict):
        candidates.append(str(analysis.get("sharedFormula") or ""))
        candidates.append(str(analysis.get("content") or ""))
    for step in problem.get("steps", [])[:4]:
        if isinstance(step, dict):
            candidates.append(str(step.get("content") or ""))
    formulas = []
    for candidate in candidates:
        formulas.extend(re.findall(r"\\\[[\s\S]*?\\\]", candidate))
    return formulas[-1] if formulas else profile["principle"]


def build_student_exploration(problem: dict, profile: dict) -> dict:
    taxonomy = problem["taxonomy"]
    skills = taxonomy.get("skills", [])
    skill_text = "、".join(skills[:2]) or taxonomy["familyName"]
    formula = problem_formula(problem, profile)
    family_focus = problem.get("learningPath", {}).get("familyFocus", {})
    mistake_candidates = []
    for step in problem.get("steps", []):
        if isinstance(step, dict):
            mistake_candidates.extend(step.get("commonMistakes", []))
    first_mistake = family_focus.get("misconception") or (
        mistake_candidates[0] if mistake_candidates else profile["misconception"]
    )
    family_observe = family_focus.get("observe") or (skills[0] if skills else taxonomy["familyName"])
    stages = [
        {
            "title": f"先排除本题最容易出现的误判",
            "prompt": (
                f"暂不代入数据。阅读“{problem['title']}”后，判断为什么“{first_mistake}”会导致错误，"
                f"再写出研究对象、过程边界和首先要确定的“{skill_text}”。"
            ),
            "thought": f"最值得警惕的不是算错，而是：{first_mistake}。",
            "check": f"先执行：{profile['first']}。再检查题设中的方向、接触、阶段或临界条件是否已经进入模型。",
            "correction": f"本题解析中的关键关系为：\n\n{formula}\n\n先建立关系，再决定哪些数值需要代入。",
            "takeaway": f"本题族的母题动作是“{profile['first']}”；看到新情境时应复用这个动作，而不是复用答案。",
        },
        {
            "title": f"观察会使“{family_observe}”发生转折的条件",
            "prompt": (
                f"改变动画中的一个关键参数，指出哪个时刻、方向、图像趋势或临界条件最先发生变化；"
                f"再说明“{profile['invariant']}”为什么仍成立。"
            ),
            "thought": f"若只比较动画外观，我可能忽略“{skills[-1] if skills else '边界条件'}”已经改变。",
            "check": f"把变化前后都放回关系：\n\n{formula}\n\n逐项区分模型不变量与由参数决定的结果。",
            "correction": f"真正保持的是：{profile['invariant']}。数值结论需要在新条件下重新计算并检查边界。",
            "takeaway": f"与同题族其他题相比，本题真正需要追踪的是“{skill_text}”如何受条件变化控制。",
        },
    ]
    for index, stage in enumerate(stages):
        preset = animation_preset(problem, 0.0 if index == 0 else 0.72, index == 1)
        if preset:
            stage["animationPreset"] = preset
    return {
        "generatedBy": GENERATOR_ID,
        "title": f"从“{taxonomy['familyName']}”开始探索",
        "opening": (
            f"先把“{problem['title']}”还原成可复用的物理模型。"
            "下面两步先要求预测和解释，再展开检验。"
        ),
        "stages": stages,
    }


def build_real_life_case(problem: dict, profile: dict, exact_family_source: dict | None) -> dict:
    taxonomy = problem["taxonomy"]
    skills = "、".join(taxonomy.get("skills", [])[:2]) or taxonomy["familyName"]
    formula = problem_formula(problem, profile)
    resource = copy.deepcopy(RESOURCES[profile["resource"]])
    resource["useFor"] = (
        f"用交互或教材内容复核本题涉及的“{skills}”，"
        "并把资源中的变量对应回题目的动画与图表。"
    )
    resource["matchReason"] = (
        f"该资源覆盖“{taxonomy['modelName']}”的核心关系，"
        f"可用于检验本题所属“{taxonomy['familyName']}”题族的建模步骤。"
    )
    result = {
        "generatedBy": GENERATOR_ID,
        "title": f"{profile['reality']}：现实中的“{taxonomy['familyName']}”",
        "scene": profile["scene"],
        "mapping": (
            f"{profile['mapping']} 当前题目“{problem['title']}”训练的"
            f"“{skills}”正是完成这种映射时需要识别的量。"
        ),
        "sharedModel": (
            f"本题可使用关系：\n\n{formula}\n\n"
            f"更一般的模型关系是：\n\n{profile['principle']}\n\n"
            f"{profile['invariant']}，因而动画与现实案例共享同一控制结构。"
        ),
        "realityFactors": profile["factors"],
        "authoritativeResources": [resource],
        "question": (
            f"把“{problem['title']}”改写成上述现实场景后，"
            "应测量哪三个物理量，怎样用同一主关系判断结果是否满足安全或运行边界？"
        ),
        "answer": (
            f"先测量题目所对应的状态量、控制参数和边界量，再按"
            f"“{profile['first']}”建立模型。可先使用：\n\n{formula}\n\n"
            "把测量值代入后，还必须检查方向、接触、阶段或临界条件；"
            "只有主方程和边界条件同时满足，现实结论才成立。"
        ),
        "rubric": [
            "指出现实对象与题目研究对象、过程边界的对应关系。",
            f"写出或说明关系 {formula}，并解释关键变量。",
            "说明至少一个现实修正因素，并完成安全或临界条件检查。",
        ],
    }
    if exact_family_source:
        videos = exact_family_source.get("realLifeCase", {}).get("videos", [])
        if videos:
            result["videos"] = copy.deepcopy(videos[:1])
    if "videos" not in result:
        video = curated_video(problem)
        if video:
            result["videos"] = [video]
    for video in result.get("videos", []):
        if isinstance(video, dict):
            video["kind"] = classify_video(video)
    return result


def wrong_option(value: str, text: str, tag: str, feedback: str, prompt: str | None = None) -> dict:
    diagnosis = {"tag": tag, "feedback": feedback}
    if prompt:
        diagnosis["prompt"] = prompt
    return {"value": value, "text": text, "diagnosis": diagnosis}


def stable_index(seed: str, size: int) -> int:
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    return int.from_bytes(digest[:4], "big") % size


def relabel_choices(section: dict, seed: str, target_label: str) -> None:
    options = section["options"]
    correct_value = section["answer"]
    correct_option = None
    wrong_options = []
    for index, option in enumerate(options):
        order_key = hashlib.sha256(f"{seed}:{index}".encode("utf-8")).digest()
        if option["value"] == correct_value:
            correct_option = option
        else:
            wrong_options.append((order_key, option))
    wrong_options.sort(key=lambda item: item[0])
    labels = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    target_index = labels.index(target_label)
    ordered = [item[1] for item in wrong_options]
    ordered.insert(target_index, correct_option)
    for index, option in enumerate(ordered):
        option["value"] = labels[index]
    section["answer"] = target_label
    section["options"] = ordered


def build_cycle_answer_labels(problems: list[dict]) -> dict[str, tuple[str, str]]:
    playable = [
        problem for problem in problems
        if problem.get("animation", {}).get("enabled") is True
        and problem.get("animation", {}).get("playable") is True
    ]
    labels = "ABCD"
    result = {}
    for problem in playable:
        existing = problem.get("learningCycle", {}).get("review", {}).get("answer")
        review_label = existing if isinstance(existing, str) and existing in labels else labels[stable_index(problem["id"] + ":review-answer", 4)]
        prediction_label = labels[(labels.index(review_label) + 2) % 4]
        result[problem["id"]] = (prediction_label, review_label)
    counts = {label: sum(pair[1] == label for pair in result.values()) for label in labels}
    while max(counts.values()) - min(counts.values()) > 4:
        source = max(labels, key=lambda label: counts[label])
        target = min(labels, key=lambda label: counts[label])
        candidates = [
            problem_id for problem_id, pair in result.items()
            if pair[1] == source and problem_id not in HANDCRAFTED_LEARNING_CYCLE_IDS
        ]
        candidates.sort(key=lambda problem_id: hashlib.sha256((problem_id + ":rebalance").encode("utf-8")).digest())
        problem_id = candidates[0]
        result[problem_id] = (labels[(labels.index(target) + 2) % 4], target)
        counts[source] -= 1
        counts[target] += 1
    return result


def build_learning_cycle(
    problem: dict,
    profile: dict,
    answer_labels: tuple[str, str] = ("B", "D"),
) -> dict:
    taxonomy = problem["taxonomy"]
    formula = problem_formula(problem, profile)
    review_prompts = [
        "隔一段时间后再看同题族变式，下列迁移方法正确的是（ ）。",
        f"重新遇到“{taxonomy['familyName']}”的新情境时，哪种处理最可靠？",
        "原题数据和情境都发生变化后，下面哪种做法仍然成立？",
        f"检验自己是否真正掌握“{taxonomy['familyName']}”时，应选择哪种分析方式？",
    ]
    review = {
        "title": f"延时复习：迁移“{taxonomy['familyName']}”",
        "prompt": review_prompts[stable_index(problem["id"] + ":review-prompt", len(review_prompts))],
        "answer": "B",
        "explanation": (
            f"同题族迁移时应保留“{profile['invariant']}”这一模型不变量，"
            "同时根据新条件重算参数结果并重新检查边界。"
        ),
        "options": [
            wrong_option(
                "A",
                "题目名称相似，原题的数值答案可以直接沿用",
                "只看表面情境",
                "同一模型不等于同一参数，数值答案通常不能直接迁移。",
            ),
            {
                "value": "B",
                "text": "保留核心模型，重新代入条件并检查适用范围与临界边界",
            },
            wrong_option(
                "C",
                "只要公式相同，就不需要重新判断研究对象和过程",
                "忽略模型前提",
                "公式的物理量定义依赖研究对象、方向和过程边界。",
            ),
            wrong_option(
                "D",
                "动画看起来连续，就说明整个过程只能使用一个方程",
                "忽略分段",
                "接触、受力或运动性质改变时，即使画面连续也必须分段。",
            ),
        ],
    }
    relabel_choices(review, problem["id"] + ":review-options", answer_labels[1])
    return {
        "generatedBy": GENERATOR_ID,
        "intervalDays": [1, 3, 7, 14, 30],
        "review": review,
    }


def build_required_two_study_tracks(problem: dict, profile: dict) -> dict:
    taxonomy = problem["taxonomy"]
    skills = taxonomy.get("skills", [])
    exam_connections = problem.get("examConnections", [])
    gaokao_count = sum(item.get("type") == "gaokao" for item in exam_connections)
    competition_count = sum(item.get("type") == "competition" for item in exam_connections)
    competition = COMPETITION_TRACKS.get(
        taxonomy["modelId"],
        {
            "mathTools": ["矢量分解", "一元函数关系", "量纲与极限检验"],
            "upgrade": "从课内直接模型升级到陌生情境、参数变化和多阶段综合。",
            "boundary": "超出课内的规律必须由题面给出或完成必要推导，不预设大学课程结论。",
        },
    )
    return {
        "generatedBy": GENERATOR_ID,
        "defaultTrack": "gaokao",
        "gaokao": {
            "title": "高考轨",
            "badge": "课内模型与规范表达",
            "goal": f"稳定掌握“{taxonomy['familyName']}”，在高考情境中完成识别、列式、计算和边界检查。",
            "method": f"先执行“{profile['first']}”，再完成原题解析、近似题和高考真题迁移。",
            "focus": skills[:3],
            "completion": "能够独立完成原题与近似题，并说明真题改变了哪些条件。",
            "verifiedCount": gaokao_count,
        },
        "competition": {
            "title": "竞赛衔接轨",
            "badge": "模型升级与数学准备",
            "goal": competition["upgrade"],
            "method": f"保留核心不变量“{profile['invariant']}”，再引入新增约束、近似或数学工具。",
            "mathTools": competition["mathTools"],
            "boundary": competition["boundary"],
            "completion": "能先写出物理模型与近似条件，再完成推导、量纲检查和极限情况检验。",
            "verifiedCount": competition_count,
            "resourceStatus": "已有核验竞赛真题" if competition_count else "暂无核验竞赛真题，仅进行能力准备",
        },
    }


def normalize_option_analysis(problem: dict, profile: dict) -> None:
    analyses = problem.get("optionAnalyses")
    if not isinstance(analyses, list) or not analyses:
        return
    thinking = next(
        (item.get("thinking") for item in analyses if isinstance(item, dict) and item.get("thinking")),
        profile["first"],
    )
    formula = next(
        (item.get("formula") for item in analyses if isinstance(item, dict) and item.get("formula")),
        profile["principle"],
    )
    analysis = problem.get("analysis")
    if not isinstance(analysis, dict):
        analysis = {"title": "解析"}
        problem["analysis"] = analysis
    analysis.setdefault("sharedThinking", thinking)
    analysis.setdefault("sharedFormula", formula)
    for item in analyses:
        if isinstance(item, dict):
            item.pop("thinking", None)
            item.pop("formula", None)
    presentation = problem.setdefault("analysisPresentation", {})
    presentation["collapseEachStep"] = True
    presentation["optionMode"] = infer_option_mode(problem)


def option_text(option: object) -> str:
    if isinstance(option, dict):
        return str(option.get("text") or option.get("label") or option.get("title") or "")
    return str(option or "")


def infer_option_mode(problem: dict) -> str:
    question = str(problem.get("question") or "")
    independent_stem = re.compile(
        r"下列(?:说法|叙述|判断|选项)|(?:说法|叙述)中|"
        r"关于[^。；]{0,40}(?:说法|叙述)|判断下列"
    )
    if independent_stem.search(question):
        return "independent-statements"
    options = problem.get("options", [])
    compact = 0
    for option in options:
        text = re.sub(r"^\s*[A-H][.．、:：]?\s*", "", option_text(option), flags=re.I)
        if len(re.findall(r"[\u3400-\u9fff]", text)) <= 6:
            compact += 1
    if options and compact / len(options) >= 0.75:
        return "shared-solution"
    direct_answer_stem = re.compile(
        r"(?:求|计算|确定)[^。；]{0,80}"
        r"(?:值|大小|比值|范围|表达式|速度|时间|高度|距离|功率|功|加速度|角速度)|"
        r"(?:判断|确定)[^。；]{0,100}(?:之间的关系|方向及关系)|"
        r"(?:分别为|关系为|关系是)\s*[？?]?\s*$|"
        r"(?:为|是|等于|不能超过|至少为|至多为|可能为)\s*[（(][^）)]*[）)]"
    )
    if direct_answer_stem.search(question):
        return "shared-solution"
    return "independent-statements"


def verified_exam_sources(problems: list[dict]) -> tuple[dict[str, dict], dict[str, dict]]:
    by_family = {}
    by_model = {}
    for problem in problems:
        if not problem.get("examConnections"):
            continue
        taxonomy = problem.get("taxonomy", {})
        by_family.setdefault(taxonomy.get("familyId"), problem)
        by_model.setdefault(taxonomy.get("modelId"), problem)
    return by_family, by_model


def enrich_problem(
    problem: dict,
    by_family: dict[str, dict],
    by_model: dict[str, dict],
    learning_paths: dict[str, dict],
    cycle_answer_labels: dict[str, tuple[str, str]],
) -> None:
    problem.pop("source", None)
    problem.pop("summary", None)
    for connection in problem.get("examConnections", []):
        if isinstance(connection, dict):
            connection.setdefault("relation", "原始核验")
    normalize_video_kinds(problem)
    learning_cycle = problem.get("learningCycle")
    if isinstance(learning_cycle, dict):
        learning_cycle.pop("prediction", None)
    path = learning_paths.get(problem["id"])
    if path:
        problem["learningPath"] = copy.deepcopy(path)
    else:
        problem.pop("learningPath", None)
    if problem.get("chapter") in EXCLUDED_CHAPTERS:
        taxonomy = problem.get("taxonomy", {})
        profile = MODEL_PROFILES.get(taxonomy.get("modelId"))
        animation = problem.get("animation", {})
        if (
            profile
            and animation.get("enabled") is True
            and animation.get("playable") is True
            and (
                not problem.get("learningCycle")
                or problem.get("learningCycle", {}).get("generatedBy") == GENERATOR_ID
            )
        ):
            problem["learningCycle"] = build_learning_cycle(
                problem,
                profile,
                cycle_answer_labels.get(problem["id"], ("B", "D")),
            )
        if profile:
            problem["studyTracks"] = build_required_two_study_tracks(problem, profile)
        return
    taxonomy = problem.get("taxonomy", {})
    model_id = taxonomy.get("modelId")
    profile = MODEL_PROFILES.get(model_id)
    if not profile:
        raise ValueError(f"{problem.get('id')}: missing learning profile for {model_id}")
    normalize_option_analysis(problem, profile)
    exact_family_source = by_family.get(taxonomy.get("familyId"))
    exploration = problem.get("studentExploration")
    if not exploration or exploration.get("generatedBy") == GENERATOR_ID:
        problem["studentExploration"] = build_student_exploration(problem, profile)
    real_life = problem.get("realLifeCase")
    if not real_life or real_life.get("generatedBy") == GENERATOR_ID:
        problem["realLifeCase"] = build_real_life_case(problem, profile, exact_family_source)
    animation = problem.get("animation", {})
    if (
        animation.get("enabled") is True
        and animation.get("playable") is True
        and problem.get("id") not in HANDCRAFTED_LEARNING_CYCLE_IDS
    ):
        cycle = problem.get("learningCycle")
        if not cycle or cycle.get("generatedBy") == GENERATOR_ID:
            problem["learningCycle"] = build_learning_cycle(
                problem,
                profile,
                cycle_answer_labels.get(problem["id"], ("B", "D")),
            )
    exam_source = exact_family_source if exact_family_source and exact_family_source.get("examConnections") else by_model.get(model_id)
    if exam_source and exam_source.get("examConnections"):
        connections = copy.deepcopy(exam_source["examConnections"])
        same_family = exam_source.get("taxonomy", {}).get("familyId") == taxonomy.get("familyId")
        for item in connections:
            item["relation"] = "同一题族" if same_family else "同一模型"
            item["matchReason"] = (
                (
                    f"该真题与当前题同属“{taxonomy['familyName']}”题族，"
                    "核心约束、主方程和边界检查一致；差别主要在情境、数据或设问层级。"
                )
                if same_family else
                (
                    f"该真题与当前题同属“{taxonomy['modelName']}”模型，但属于不同题族；"
                    "用于综合迁移，需重新识别过程结构和边界条件。"
                )
            )
        if not problem.get("examConnections"):
            problem["examConnections"] = connections


def render_json(problem: dict) -> str:
    return json.dumps(problem, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="write missing learning content")
    args = parser.parse_args()

    paths = problem_paths()
    loaded = [(path, load_problem(path)) for path in paths]
    by_family, by_model = verified_exam_sources([problem for _, problem in loaded])
    learning_paths = build_learning_paths([problem for _, problem in loaded])
    cycle_answer_labels = build_cycle_answer_labels([problem for _, problem in loaded])
    pending = []
    for path, problem in loaded:
        original = render_json(problem)
        enrich_problem(problem, by_family, by_model, learning_paths, cycle_answer_labels)
        updated = render_json(problem)
        if updated == original:
            continue
        pending.append(path)
        if args.write:
            path.write_text(updated, encoding="utf-8")

    action = "updated" if args.write else "pending"
    print(f"{len(pending)} problem file(s) {action}")
    if pending and not args.write:
        for path in pending[:20]:
            print(f"  {path.relative_to(ROOT)}")
        if len(pending) > 20:
            print(f"  ... and {len(pending) - 20} more")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
