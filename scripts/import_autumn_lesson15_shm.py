#!/usr/bin/env python3
"""Import and independently verify Autumn lesson 15: simple harmonic motion."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/problems"
INDEX = OUT / "index.json"
GUIDES = ROOT / "data/chapter-guides.json"
CHAPTER = "秋季课时15：简谐振动及其描述"


def q(group, n, title, kind, answer, stem, options, thinking, formula, derivation, family, variant):
    return locals()


ROWS = [
q("course",1,"机械振动的识别","multiple-choice","ACD","下列运动中属于机械振动的有（　）。",["A. 树枝在风的作用下的运动","B. 竖直向上抛出的物体的运动","C. 说话时声带的振动","D. 爆炸声引起的窗扇的运动"],"判断物体是否在平衡位置附近做往复运动；机械振动不要求严格周期。",r"\[\text{机械振动：物体在平衡位置附近的往复运动}\]","A、C、D 都存在平衡位置附近的往复运动；竖直上抛物体只完成一次上升和下降，不是在平衡位置附近往复，B 错。故选 ACD。","concept","mechanical_vibration"),
q("course",2,"振子由端点趋近平衡位置","single-choice","C","如图，弹簧振子在 \(B、C\) 之间做简谐运动，位于 \(O\) 点时弹簧处于原长。在振子从 \(C\) 运动到 \(O\) 的过程中（　）。",["A. 速度不断增大，加速度不断增大","B. 弹簧形变不断增大，加速度不断增大","C. 速度不断增大，加速度不断减小","D. 弹簧形变不断增大，加速度不断减小"],"从最大位移向平衡位置运动时，回复力做正功，位移绝对值减小。",r"\[a=-\omega^2x,\qquad v=\omega\sqrt{A^2-x^2}\]","从 C 到 O，\(|x|\) 与弹簧形变量均减小，所以加速度大小减小；回复力与速度同向，速度增大。故 C 正确。","kinematics","endpoint_to_equilibrium"),
q("course",3,"振动图像判读","multiple-choice","DE","弹簧振子以 \(O\) 为平衡位置，在 \(A、B\) 间做简谐运动，取向左为正，位移图像如图。判断正确的是（多选）。",["A. \(t=0.8\,\mathrm s\) 时速度为零","B. \(t=0.2\,\mathrm s\) 时振子在 O 点右侧 6 cm 处","C. \(t=0.4\,\mathrm s\) 时加速度为零","D. \(t=0.6\,\mathrm s\) 和 \(t=1.0\,\mathrm s\) 时速度相同","E. \(t=0.4\,\mathrm s\) 到 \(0.8\,\mathrm s\) 内速度逐渐增大"],"先由相邻同相位点读出周期，再用图线斜率判断速度、用 \(a=-\omega^2x\) 判断加速度。",r"\[A=12\,\mathrm{cm},\quad T=1.6\,\mathrm s,\quad x=12\sin\frac{5\pi t}{4}\]","0.8 s 时过平衡位置，速率最大，A 错；0.2 s 时位于左侧且位移不是 6 cm，B 错；0.4 s 位于正向端点，加速度不为零，C 错。0.6 s 与 1.0 s 图线斜率相同，速度相同，D 对；0.4 s 到 0.8 s 从端点趋近平衡位置，速率增大，E 对。","graph","graph_reading"),
q("course",4,"位移速度加速度图像","multiple-choice","BC","图示为水平弹簧振子的位移—时间图像，判断可能正确的速度—时间图像和加速度—时间图像（多选）。",["A. 速度图像 A","B. 速度图像 B","C. 加速度图像 C","D. 加速度图像 D"],"速度比位移超前四分之一周期；加速度与位移始终反相。",r"\[v=\frac{\mathrm dx}{\mathrm dt},\qquad a=-\omega^2x\]","初始时 \(x=0\) 且向负方向运动，所以速度为负的最大值，对应 B。初始加速度为零；随后 \(x<0\)，故 \(a>0\)，对应 C。故选 BC。","graph","xva_graph"),
q("course",5,"振动图像基本量","calculation",r"\(A=0.10\,\mathrm m,\ T=0.40\,\mathrm s,\ f=2.5\,\mathrm{Hz},\ \Delta x=0.10\,\mathrm m,\ s=0.50\,\mathrm m\)","一个质点的简谐运动图像如图。求振幅、周期、频率，以及从 \(t=0\) 开始的 \(0.5\,\mathrm s\) 内位移和路程。",[],"从峰值读振幅，从相邻峰值读周期；路程按经过的四分之一周期段累计。",r"\[f=\frac1T,\qquad 0.5\,\mathrm s=\frac54T\]","图中振幅为 0.10 m，相邻正峰在 0.1 s 与 0.5 s，故周期 0.40 s、频率 2.5 Hz。质点从平衡位置正向出发，经过一周又四分之一周到达正向端点，所以位移为 0.10 m，路程为 \(4A+A=0.50\,\mathrm m\)。","graph","basic_quantities"),
q("course",6,"同一点第三次经过时间","single-choice","C","质点从平衡位置 O 开始计时，3 s 后第一次经过 M 点；再过 2 s 第二次经过 M 点。第三次经过 M 点还需要多久？",["A. 8 s","B. 4 s","C. 14 s",r"D. \(\dfrac{10}{3}\,\mathrm s\)"],"同一位置相邻两次经过通常方向相反；把第一次与第二次的相位关于端点对称。",r"\[\frac{\theta}{\omega}=3,\qquad \frac{\pi-\theta}{\omega}=5\]","两式相加得 \(\pi/\omega=8\,\mathrm s=T/2\)，所以 \(T=16\,\mathrm s\)。第三次经过 M 与第一次同方向，相隔一周期，发生在 19 s；从第二次的 5 s 起还需 14 s。故 C 正确。","phase","third_pass"),
q("course",7,"已知初态求位置与最短时间","multiple-choice","AC","质点以 O 为平衡位置做简谐振动，振幅 8 cm、周期 4 s。\(t=0\) 时在 \(x=4\,\mathrm{cm}\) 处沿负方向运动，判断正确的是（多选）。",[r"A. \(t=1.0\,\mathrm s\) 时 \(x=-4\sqrt3\,\mathrm{cm}\)",r"B. \(t=1.0\,\mathrm s\) 时 \(x=+4\sqrt3\,\mathrm{cm}\)",r"C. 到 \(x=-4\,\mathrm{cm}\) 的最短时间为 \(\dfrac23\,\mathrm s\)",r"D. 到 \(x=-4\,\mathrm{cm}\) 的最短时间为 \(\dfrac16\,\mathrm s\)"],"用余弦表达式，把初始位置和速度方向共同用于确定初相。",r"\[x=8\cos\left(\frac\pi2t+\frac\pi3\right)\mathrm{cm}\]","代入 \(t=1\) 得 \(x=8\cos(5\pi/6)=-4\sqrt3\,\mathrm{cm}\)，A 对。首次到达 \(-4\,\mathrm{cm}\) 时相位为 \(2\pi/3\)，相位增加 \(\pi/3\)，所需时间 \((\pi/3)/(\pi/2)=2/3\,\mathrm s\)，C 对。","phase","initial_phase"),
q("homework",1,"漂浮玻璃管的简谐运动","single-choice","C","装有液体的玻璃管竖直漂浮，向下缓慢按压后释放，忽略阻力，其振动图像如图。下列说法正确的是（　）。",["A. 玻璃管所受浮力就是回复力","B. 动能和重力势能相互转化，玻璃管机械能守恒","C. 振动频率与按压深度无关",r"D. 在 \(t_1\sim t_2\) 内管子向下做加速运动"],"回复力是合力，不是浮力本身；简谐振动周期由系统参数决定，与小振幅无关。",r"\[F_{回}=F_b-mg=-\rho gSx,\qquad \omega=\sqrt{\frac{\rho gS}{m}}\]","A 把浮力与合回复力混同；浮力对管做功，管自身的机械能并不守恒，B 错。在简谐近似内频率与按压深度无关，C 对。图中 \(t_1\) 到 \(t_2\) 从下端点向平衡位置向上加速，D 错。","vertical","floating_tube"),
q("homework",2,"振动方程判读","single-choice","A",r"水平弹簧振子的振动方程为 \(x=5\sin(10\pi t+\pi/2)\,\mathrm{cm}\)。判断正确的是（　）。",["A. 周期为 0.2 s","B. \(t=0\) 时位于 M 点","C. \(t=0.05\,\mathrm s\) 时速度最小","D. 从 M 到 O 过程中加速度减小、动能减小"],"从方程直接读取角频率和初态，再结合端点、平衡位置的速度特点判断。",r"\[\omega=10\pi,\quad T=\frac{2\pi}{\omega}=0.2\,\mathrm s\]","A 正确。\(t=0\) 时 \(x=+5\,\mathrm{cm}\)，位于右端 N，B 错；0.05 s 时相位为 \(\pi\)，位于平衡位置且速率最大，C 错；从 M 到 O 加速度大小减小而动能增大，D 错。","phase","equation_reading"),
q("homework",3,"端点出发的振动方程","single-choice","C","弹簧振子在相距 20 cm 的 B、C 两点间振动，平衡位置为 O。经过 B 点开始计时，0.5 s 后首次到达 C。判断正确的是（　）。",["A. 周期为 2.0 s",r"B. \(x=0.2\sin(2\pi t+\pi/2)\,\mathrm m\)","C. 由 C 到 O 加速度不断减小","D. 5 s 末位移为 \(-0.1\,\mathrm m\)"],"从一个端点首次到达另一端点经历半个周期，振幅为端点间距的一半。",r"\[A=0.10\,\mathrm m,\quad \frac T2=0.5\,\mathrm s\Rightarrow T=1.0\,\mathrm s\]","A 错；B 的振幅误写为 0.2 m。由 C 到 O，位移绝对值减小，故加速度大小不断减小，C 对。5 s 是 5 个周期，质点回到 B 点，位移为 \(+0.1\,\mathrm m\)，D 错。","kinematics","endpoint_period"),
q("homework",4,"两次经过同一点","single-choice","C","振子在相距 16 cm 的 A、B 间振动，从 O 点向右开始计时，0.3 s 首次经过 C，再过 0.2 s 第二次经过 C。判断正确的是（　）。",["A. 在 A 点具有正向最大加速度和位移","B. 还需 1.2 s 第三次经过 C","C. 6.8 s 内路程 136 cm、位移 8 cm","D. 改变振幅，周期和机械能均改变"],"同一位置连续两次经过的相位关于右端点对称，由两次时刻联立确定周期。",r"\[\omega(0.3)+\omega(0.5)=\pi\Rightarrow T=1.6\,\mathrm s\]","A 点是正向最大位移，但加速度负向，A 错。第三次经过 C 在首次经过后一周期，即 1.9 s，从第二次起还需 1.4 s，B 错。6.8 s 等于 4 个周期加 0.4 s：四周期路程 \(16A=128\,\mathrm{cm}\)，再由 O 到 A 走 8 cm，故路程 136 cm、位移 8 cm，C 对。理想弹簧振子的周期与振幅无关，D 错。","phase","two_passes"),
q("homework",5,"弹力时间图像","single-choice","D","竖直弹簧下悬小球，传感器记录弹力随时间变化如图，\(g=10\,\mathrm{m/s^2}\)。判断正确的是（　）。",["A. \(t=0\) 时小球处于平衡位置","B. 最低点加速度大小为 20 m/s²","C. 0～2 s 内弹力做功为 0","D. 0～2 s 内弹力冲量大小为 4 N·s"],"弹力在 0 与 4 N 间变化，平衡值为平均值 2 N；冲量等于弹力—时间图像面积。",r"\[mg=2\,\mathrm N,\quad m=0.2\,\mathrm{kg},\quad I_F=\int_0^2F\,\mathrm dt\]","\(t=0\) 弹力最大，对应最低点，A 错。最低点合力 \(4-2=2\,\mathrm N\)，加速度为 10 m/s²，B 错。0～2 s 从最低点到最高点，弹簧势能降低，弹力做正功，C 错。余弦项在半周期积分为零，平均弹力 2 N，故冲量 \(2\times2=4\,\mathrm{N\cdot s}\)，D 对。","vertical","force_time"),
q("homework",6,"双振子速度图像比较","single-choice","D","两个水平弹簧振子的劲度系数相同，速度图像如图。判断不正确的是（　）。",["A. 甲、乙周期之比为 4:3","B. 甲、乙质量之比为 16:9","C. 甲、乙机械能之比为 32:9","D. 甲、乙最大形变量之比为 16:3"],"先从图读周期和最大速度，再用 \(T\propto\sqrt m\)、\(E=mv_{max}^2/2\)、\(A=v_{max}/\omega\)。",r"\[\frac{T_甲}{T_乙}=\frac43,\quad \frac{m_甲}{m_乙}=\frac{16}{9},\quad \frac{v_{m甲}}{v_{m乙}}=\sqrt2\]","A、B 正确。机械能比为 \((16/9)\times2=32/9\)，C 正确。振幅比为 \(v_mT\) 之比，即 \(4\sqrt2:3\)，不是 16:3，因此不正确的是 D。","comparison","double_oscillator"),
q("homework",7,"浮筷振动方程","single-choice","C","木筷竖直浮在水中，按压后释放，位置图像如图；下端到水面的最小、最大距离为 \(h_1、h_2\)。判断正确的是（　）。",["A. \(t_0\) 到 \(5t_0\) 重力势能先减小后增大","B. \(3t_0\) 与 \(7t_0\) 的动量相等",r"C. \(y=\dfrac{h_2-h_1}{2}\sin(\dfrac{\pi t}{4t_0}+\dfrac\pi4)\)",r"D. 0～\(3t_0\) 位移为 \(\dfrac{\sqrt2}{2}(h_1-h_2)\)"],"相邻反向过零点相隔半周期；由初始位移和运动方向确定初相。",r"\[T=8t_0,\quad A=\frac{h_2-h_1}{2},\quad \omega=\frac\pi{4t_0}\]","\(t_0\) 到 \(5t_0\) 从最高点到最低点，重力势能持续减小，A 错；3 与 7 时刻过平衡位置但速度方向相反，B 错。图像初态对应相位 \(\pi/4\)，C 正确。0 到 \(3t_0\) 位移为 \(-A/\sqrt2=\sqrt2(h_1-h_2)/4\)，不是选项 D，故选 C。","vertical","floating_chopstick"),
q("homework",8,"正弦振动图像","multiple-choice","BC",r"弹簧振子满足 \(x=A\sin\omega t\)，图像如图。判断正确的是（多选）。",["A. 第 3 s 末与第 5 s 末位移相同","B. 周期为 8 s","C. 第 3 s 末加速度方向向下","D. 第 4 s 末速度方向改变"],"从相邻同方向过零点读周期；加速度与位移反向，速度方向只在端点改变。",r"\[T=8\,\mathrm s,\qquad a=-\omega^2x\]","3 s 时位移为正，5 s 时位移为负，A 错；0 与 8 s 是同方向过零，B 对。3 s 时位移向上、加速度向下，C 对。4 s 过平衡位置，速度方向不变，D 错。","graph","sine_graph"),
q("homework",9,"竖直振子图像与弹性势能","multiple-choice","BD","竖直弹簧振子的振动图像如图。判断正确的是（多选）。",[r"A. 圆频率为 \(\pi/2\,\mathrm{rad/s}\)",r"B. \(x=20\sin(\pi t/4)\,\mathrm{cm}\)","C. 3 s 与 5 s 时弹性势能相同","D. 3 s 到 5 s 的路程大于 20 cm"],"由图读周期 8 s。竖直弹簧的弹性势能取决于实际形变量，不只取决于相对平衡位置的绝对值。",r"\[T=8\,\mathrm s,\quad \omega=\frac\pi4,\quad x=20\sin\frac{\pi t}{4}\]","A 错、B 对。3 s 与 5 s 相对平衡位置等大反向，但弹簧实际伸长量不同，弹性势能不等，C 错。3～5 s 从正位移 \(10\sqrt2\) cm 经平衡位置到负位移 \(-10\sqrt2\) cm，路程 \(20\sqrt2>20\) cm，D 对。","vertical","vertical_graph"),
q("homework",10,"剪线后的竖直弹簧振子","multiple-choice","BC","轻弹簧下悬质量 \(2m\) 的 A，质量 \(m\) 的 B 用细线与 A 相连，静止后剪线。判断正确的是（多选）。",["A. A 到弹簧原长处速度最大",r"B. 剪线瞬间 A 的加速度大小为 \(g/2\)",r"C. A 到最高点时弹簧伸长量为 \(mg/k\)",r"D. A 到最低点时弹簧伸长量为 \(2mg/k\)"],"剪线前伸长量由总质量决定；剪线后以质量 2m 的新平衡位置为中心振动。",r"\[x_0=\frac{3mg}{k},\quad x_{eq}=\frac{2mg}{k},\quad A_x=\frac{mg}{k}\]","速度最大处是新平衡位置而非原长，A 错。初始合力为 \(3mg-2mg=mg\)，除以 2m 得 \(g/2\)，B 对。最高点伸长量 \(x_{eq}-A_x=mg/k\)，C 对；最低点为初始位置 \(3mg/k\)，D 错。","vertical","cut_string"),
q("homework",11,"橡皮泥碰撞弹簧系统","multiple-choice","CD","A、B 质量均为 \(m\)，由弹簧相连；质量 \(2m\) 的 C 下落并与 A 粘连。A、C 到最高点时 B 恰好无压力。判断正确的是（多选）。",["A. 碰撞中动量、机械能均守恒","B. 碰后 B 对地面最大压力为 4mg",r"C. 碰后 A 上升最大高度为 \(2mg/k\)",r"D. C 初始高度差 \(h=9mg/(2k)\)"],"碰撞阶段用动量守恒；粘连后上方 3m 质量围绕新平衡位置振动，并用 B 恰好失压确定最高点。",r"\[x_0=\frac{mg}{k},\quad x_{eq}=\frac{3mg}{k},\quad x_{high}=-\frac{mg}{k}\]","完全非弹性碰撞机械能不守恒，A 错。最高点与初态弹簧形变量相差 \(2mg/k\)，故 C 对；振幅为 \(4mg/k\)，最低压缩量为 \(7mg/k\)，B 最大支持力为 \(8mg\)，B 错。碰撞动量给 \(2mv=3mV\)。振动能量给 \(\tfrac12k(4mg/k)^2=\tfrac12k(2mg/k)^2+\tfrac12(3m)V^2\)，得 \(v^2=9mg^2/k\)，再由 \(v^2=2gh\) 得 \(h=9mg/(2k)\)，D 对。","energy","collision_spring"),
q("homework",12,"依次经过两点的振幅周期","multiple-choice","BC","质点沿水平方向简谐振动，依次向右通过相距 \(L\) 的 A、B。A 点位移大小为振幅一半，B 点位移大小为 A 点的 \(\sqrt3\) 倍；经过 A 开始计时，\(t\) 时刻第二次经过 B。振幅和周期可能是（多选）。",[r"A. \(\dfrac{2L}{\sqrt3-1},\ 3t\)",r"B. \(\dfrac{2L}{\sqrt3-1},\ 4t\)",r"C. \(\dfrac{2L}{\sqrt3+1},\ \dfrac{12}{5}t\)",r"D. \(\dfrac{2L}{\sqrt3+1},\ \dfrac{12}{7}t\)"],"按 A、B 位于平衡位置同侧或异侧分两种几何情形，再在相位圆上找第二次经过 B 的相位。",r"\[|x_A|=\frac A2,\qquad |x_B|=\frac{\sqrt3A}{2}\]","同侧时 \(L=A(\sqrt3-1)/2\)，故振幅为 \(2L/(\sqrt3-1)\)；从向右经过 A 到第二次经过 B 的相位差为 \(\pi/2\)，所以 \(t=T/4\)，对应 B。异侧时 \(L=A(\sqrt3+1)/2\)；相位差为 \(5\pi/6\)，所以 \(t=5T/12\)，对应 C。故选 BC。","phase","two_points"),
]

IMAGE_KEYS={"course-02","course-03","course-04","course-05",*(f"homework-{i:02d}" for i in range(1,13))}
PRESERVE=("learningPath","studentExploration","realLifeCase","learningCycle","studyTracks","examConnections","notebooklm","virtualExperiment")


def make_problem(row):
    prefix="course" if row["group"]=="course" else "hw"
    pid=f'autumn15_shm_{prefix}_{row["n"]:02d}'
    label=("课" if prefix=="course" else ("单" if row["n"]<=7 else "多"))+str(row["n"])
    steps=[
        {"stepId":1,"title":"条件提取与解题思路","content":row["thinking"]},
        {"stepId":2,"title":"对应公式","content":row["formula"]},
        {"stepId":3,"title":"完整推导与逐项判断","content":row["derivation"]},
        {"stepId":4,"title":"答案","content":r"\[\boxed{\text{"+row["answer"]+r"}}\]"},
    ]
    p={"id":pid,"chapter":CHAPTER,"title":f'{label}-{row["title"]}',"type":row["kind"],"question":row["stem"],"options":row["options"],"answer":row["answer"],"analysis":{"title":"解析","sharedThinking":row["thinking"],"sharedFormula":row["formula"]},"analysisPresentation":{"collapseEachStep":True,"optionMode":"shared-solution"},"steps":steps,"knowledge":["简谐运动",row["title"]],"practice":{"title":f'进阶近似题：{row["title"]}的条件迁移',"question":f'保持“{row["title"]}”的核心考点，改变初相、振幅或约束条件，重新判断运动状态并完成定量求解。',"answer":"先确定平衡位置、振幅、周期和初相，再用相位或能量关系求解。","thinking":"改变的不只是数值；需要重新判断方向、相位区间以及竖直弹簧的实际形变量。","difficulty":"equal-or-higher"},"animation":{"enabled":True,"level":"animated","type":"shm_model","variant":row["variant"],"playable":True,"interactive":True,"notes":f'按“{row["title"]}”展示振子运动及位移、速度、加速度关系。',"params":{"amplitude":{"label":"振幅","value":80,"min":30,"max":120,"step":5,"unit":"px"},"period":{"label":"周期","value":4,"min":1,"max":8,"step":0.5,"unit":"s"}},"timeline":{"duration":8,"loop":False}},"taxonomy":{"module":"机械振动","topic":CHAPTER,"modelId":"simple-harmonic-motion","modelName":"简谐运动","familyId":"shm-"+row["family"],"familyName":row["family"],"role":"母题" if prefix=="course" else "条件变式","difficulty":3 if prefix=="course" else 4,"variantLevel":"L2" if prefix=="course" else "L3","skills":["振动图像","相位与能量"],"prerequisites":["圆周运动投影","机械能守恒"]}}
    key=("course" if prefix=="course" else "homework")+f'-{row["n"]:02d}'
    if key in IMAGE_KEYS:p["images"]=[{"src":f'assets/problem-images/autumn-lesson15/{key}.webp',"alt":row["title"]+"原题印刷配图"}]
    return p


def main():
    entries=json.loads(INDEX.read_text(encoding="utf-8"))["problems"]
    entries=[e for e in entries if not e["id"].startswith("autumn15_shm_")]
    for row in ROWS:
        p=make_problem(row); path=OUT/(p["id"]+".json")
        if path.exists():
            old=json.loads(path.read_text(encoding="utf-8"))
            for key in PRESERVE:
                if key in old:p[key]=old[key]
        path.write_text(json.dumps(p,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        entries.append({"id":p["id"],"file":path.name})
    INDEX.write_text(json.dumps({"problems":entries},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    guides=json.loads(GUIDES.read_text(encoding="utf-8"))
    guides["chapters"][CHAPTER]={"overview":"从机械振动的识别出发，建立简谐运动的位移、速度、加速度、相位、能量与图像之间的统一联系。","laws":["回复力满足 F=-kx 时，物体相对平衡位置做简谐运动。","速度由位移图像斜率决定，加速度始终与位移反向。","同一点可在一个周期内经过两次，必须结合运动方向确定相位。"],"formulas":[{"title":"运动方程","latex":r"\[x=A\sin(\omega t+\varphi)\]","note":"振幅 A、角频率 ω 与初相 φ 共同确定运动。"},{"title":"速度与加速度","latex":r"\[v=\omega A\cos(\omega t+\varphi),\qquad a=-\omega^2x\]","note":"端点速度为零，平衡位置速率最大。"},{"title":"周期与频率","latex":r"\[T=\frac{2\pi}{\omega},\qquad f=\frac1T\]","note":"理想弹簧振子还满足 T=2π√(m/k)。"}]}
    GUIDES.write_text(json.dumps(guides,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":main()
