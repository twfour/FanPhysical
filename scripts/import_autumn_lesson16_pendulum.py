#!/usr/bin/env python3
"""Import and independently audit Autumn lesson 16: pendulum and forced vibration."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/problems"
INDEX = OUT / "index.json"
GUIDES = ROOT / "data/chapter-guides.json"
CHAPTER = "秋季课时16：单摆与受迫振动"
PRESERVE = ("learningPath", "studentExploration", "realLifeCase", "learningCycle", "studyTracks", "examConnections", "notebooklm", "virtualExperiment")
REVIEW_ANSWER_OVERRIDES = {
    "autumn16_pendulum_course_01": "C",
    "autumn16_pendulum_course_02": "C",
    "autumn16_pendulum_course_04": "C",
    "autumn16_pendulum_course_09": "C",
}


def q(group, n, title, kind, answer, stem, options, thinking, formula, derivation, family, variant, image=False, exception=""):
    return locals()


ROWS = [
q("course",1,"圆弧滑块与自由落体竞时","calculation","B 球先到达 O 点",r"有两球 A、B，A 在光滑圆弧凹槽的一端，B 在圆弧的圆心。圆弧半径远大于弧长。A、B 同时由静止释放，谁先到达 O 点？为什么？",[],"把浅圆弧上的 A 看成小角度单摆，从端点到最低点经历四分之一周期；B 做高度为 R 的自由落体。",r"\[t_A=\frac{T}{4}=\frac{\pi}{2}\sqrt{\frac{R}{g}},\qquad t_B=\sqrt{\frac{2R}{g}}\]",r"因为 \(\sqrt2<\pi/2\)，所以 \(t_B<t_A\)。B 球先到 O 点。", "pendulum-period","arc_drop_race",True),
q("course",2,"摆钟准确摆长","calculation",r"\(L_0=\dfrac{4L_1L_2}{(\sqrt{L_1}+\sqrt{L_2})^2}\)",r"一只摆钟的摆长为 \(L_1\) 时，在一段时间内快了 \(n\) 分；摆长为 \(L_2\) 时，在相同真实时间内慢了 \(n\) 分。求摆钟准确摆长 \(L_0\)。",[],"钟的示数速率与振动频率成正比，即与摆长平方根成反比；用相同真实时间消去未知时长。",r"\[\frac{t+n}{t}=\sqrt{\frac{L_0}{L_1}},\qquad \frac{t-n}{t}=\sqrt{\frac{L_0}{L_2}}\]",r"两式相加得 \(2=\sqrt{L_0}(1/\sqrt{L_1}+1/\sqrt{L_2})\)。整理得到 \(L_0=4L_1L_2/(\sqrt{L_1}+\sqrt{L_2})^2\)。", "pendulum-period","clock_length"),
q("course",3,"地球隧道中的简谐运动","calculation",r"质点做简谐运动，\(T=\sqrt{\dfrac{3\pi}{G\rho}}\)",r"设地球为密度均匀的球体，密度为 \(\rho\)。沿直径挖一条穿过地心的隧道。证明落入隧道的质点做简谐运动，并求周期。",[],r"距地心 r 处只有半径 r 内的球体对质点产生合引力；其质量正比于 \(r^3\)，故引力正比于 r 且指向地心。",r"\[M_r=\frac43\pi r^3\rho,\quad F=-\frac{GM_rm}{r^2}=-\frac{4\pi G\rho m}{3}r\]",r"运动方程为 \(\ddot r+(4\pi G\rho/3)r=0\)，因此 \(\omega^2=4\pi G\rho/3\)。由 \(T=2\pi/\omega\)，得 \(T=\sqrt{3\pi/(G\rho)}\)。", "shm-proof","earth_tunnel"),
q("course",4,"列车上坡停车时间","calculation",r"\(t=\dfrac{\pi}{2}\sqrt{\dfrac{L}{g\sin\alpha}}\)",r"长为 L 的列车无动力、无摩擦地驶上倾角为 \(\alpha\) 的斜坡，停车时仍有一部分在水平面上。求从车头开始上坡到列车停下的时间。",[],r"设进入斜坡的列车长度为 x，坡上部分质量为 \(Mx/L\)，沿坡方向的重力分量构成与 x 成正比的回复力。",r"\[M\ddot x=-\frac{Mx}{L}g\sin\alpha,\qquad \omega=\sqrt{\frac{g\sin\alpha}{L}}\]",r"车头刚上坡时 \(x=0\) 且速度最大，停车时 x 首次达到最大值，对应简谐运动的四分之一周期。因此 \(t=\pi/(2\omega)=\frac\pi2\sqrt{L/(g\sin\alpha)}\)。", "shm-proof","train_slope",True),
q("course",5,"转速计共振读数","fill-in",r"四个钢片均为 \(60\,\mathrm{Hz}\)；电动机转速为 \(3600\,\mathrm{r/min}\)",r"转速计上四个钢片的固有频率依次为 80 Hz、60 Hz、40 Hz、20 Hz。与电动机接触后 b 钢片振幅最大，求四钢片此时的振动频率和电动机转速。",[],"稳定受迫振动的频率等于驱动力频率；b 共振说明驱动力频率等于 b 的固有频率 60 Hz。",r"\[f_{驱}=60\,\mathrm{Hz},\qquad n=60f_{驱}\]",r"四个钢片都以驱动力频率 60 Hz 振动，只是振幅不同。转速为 \(60\times60=3600\,\mathrm{r/min}\)。", "forced-vibration","resonance_meter",True),
q("course",6,"多单摆受迫振动","multiple-choice","CD",r"张紧的水平绳上挂着四个单摆，让 b 摆摆动，其余各摆也摆动起来。可以发现（多选）（　）。",["A. a 摆摆动周期最短","B. c 摆摆动周期最长","C. 各摆摆动的周期均与 b 摆相同","D. d 摆振幅最大"],"其余摆均受 b 摆通过水平绳施加的周期性驱动力；稳定后频率由驱动力决定，固有频率最接近 b 的 d 摆发生最强共振。",r"\[f_{受迫}=f_b,\qquad A(f)\text{ 在 }f\approx f_0\text{ 时最大}\]",r"所有受迫摆的周期都等于 b 摆的周期，故 C 对，A、B 错。图中 d 与 b 摆长相同，固有频率相同，d 的振幅最大，D 对。", "forced-vibration","coupled_pendulums",True),
q("course",7,"双振子受迫振动比较","single-choice","C",r"甲、乙弹簧振子的固有频率分别为 \(f\)、\(4f\)，二者均在频率为 \(2f\) 的驱动力作用下做受迫振动。判断正确的是（　）。",["A. 甲振幅较大，振动频率为 f","B. 乙振幅较大，振动频率为 4f","C. 甲振幅较大，振动频率为 2f","D. 乙振幅较大，振动频率为 2f"],"稳定受迫振动频率等于驱动力频率；比较驱动角频率与两系统固有角频率的接近程度。",r"\[A\propto\frac1{|\omega_0^2-\omega^2|},\quad |(2f)^2-f^2|<|(4f)^2-(2f)^2|\]",r"二者都以 \(2f\) 振动。甲系统的频率平方差为 \(3f^2\)，乙为 \(12f^2\)，在阻尼条件相近时甲振幅较大，故 C 正确。", "forced-vibration","double_forced"),
q("course",8,"共振的利用与防止","calculation","利用共振：B、D；防止共振：C；A 不属于典型共振应用",r"判断下列实例中哪些利用共振，哪些需要防止共振：A. 跳水运动员从跳板后端走向前端；B. 起跳前“颠板”；C. 轮船在风浪中行驶；D. 小提琴音箱。",[],"判断外界周期性作用是否接近系统固有频率，以及振幅增大是目标还是危险。",r"\[f_{驱}\approx f_0\Rightarrow\text{共振，振幅显著增大}\]",r"“颠板”通过节奏配合跳板固有振动来增大振幅，B 利用共振；小提琴音箱通过共鸣增强声音，D 利用共振。轮船应避免风浪频率接近横摇固有频率，C 防止共振。A 只是改变支点位置，不是典型周期驱动。", "resonance","resonance_cases"),
q("course",9,"共振筛调谐","multiple-choice","AD",r"共振筛在某电压下偏心轮转速为 60 r/min，共振曲线峰值在 0.8 Hz。降低/增大电压会降低/提高驱动频率；增加质量会增大筛子固有周期。为增大振幅，可采用（多选）（　）。",["A. 降低输入电压","B. 增大输入电压","C. 增加筛子质量","D. 减小筛子质量"],"当前驱动频率为 1 Hz，高于固有频率 0.8 Hz；要增大振幅，应让两者靠近。",r"\[f_{驱}=\frac{60}{60}=1\,\mathrm{Hz},\qquad f_0=0.8\,\mathrm{Hz}\]",r"降低电压可降低偏心轮转速，使 \(f_{驱}\) 从 1 Hz 靠近 0.8 Hz，A 对。减小筛子质量会减小固有周期、提高固有频率，使 \(f_0\) 靠近 1 Hz，D 对。B、C 都使频率差增大。", "resonance","resonance_tuning",True),
q("homework",1,"月球单摆共振曲线","single-choice","D",r"月球表面单摆的共振曲线峰值位于 \(f=0.50\,\mathrm{Hz}\)，振幅约 8 cm。判断正确的是（　）。",["A. 摆长约为 8 cm","B. 固有周期约为 0.5 s","C. 增大摆长，固有频率增大","D. 增大摆长，共振峰向左移动"],"共振峰横坐标给出固有频率；摆长增大使固有频率减小。图中 8 cm 是振幅而非摆长。",r"\[T_0=\frac1{f_0}=2\,\mathrm s,\qquad f_0=\frac1{2\pi}\sqrt{\frac gL}\]",r"A 混淆振幅与摆长；B 把频率倒数算错。增大 L 时 \(f_0\) 减小，共振峰向低频方向即左侧移动，D 正确。", "pendulum-resonance","moon_curve",True),
q("homework",2,"子弹射入沙袋单摆","single-choice","D",r"摆长 1 m、沙袋质量 0.99 kg，10 g 子弹以 50 m/s 水平射入并留在沙袋中，取 \(g\approx\pi^2\)。判断正确的是（　）。",["A. 子弹刚射入沙袋时的速度为 1 m/s","B. 单摆周期为 1 s","C. 减小入射速度，单摆周期减小","D. 固定在加速向下运动的电梯中，周期增大"],"碰撞只决定初始振幅，理想小角单摆周期由摆长和等效重力决定。",r"\[(0.01)(50)=(1.00)v\Rightarrow v=0.50\,\mathrm{m/s},\quad T=2\pi\sqrt{\frac1{\pi^2}}=2\,\mathrm s\]",r"A、B 错。小角度范围内改变入射速度只改变振幅，周期不变，C 错。电梯向下加速时 \(g_{效}=g-a\) 变小，\(T=2\pi\sqrt{L/g_{效}}\) 增大，D 对。", "pendulum-period","bullet_pendulum",True),
q("homework",3,"单摆测行星自转周期","single-choice","B",r"相同时间 t 内，摆长为 L 的单摆在行星两极完成 \(N_1\) 次全振动，在赤道完成 \(N_2\) 次。行星半径 R，求自转周期。",[r"A. \(\sqrt{\dfrac{L(N_1^2-N_2^2)t^2}{R}}\)",r"B. \(\sqrt{\dfrac{Rt^2}{L(N_1^2-N_2^2)}}\)",r"C. \(\sqrt{\dfrac{Lt^2}{R(N_1^2-N_2^2)}}\)",r"D. \(\sqrt{\dfrac{R(N_1^2-N_2^2)t^2}{L}}\)"],r"两极没有自转离心效应；赤道有效重力比两极小 \(\omega^2R\)。由单摆频率反求两地有效重力。",r"\[g_p=4\pi^2L\frac{N_1^2}{t^2},\quad g_e=4\pi^2L\frac{N_2^2}{t^2},\quad g_p-g_e=\omega^2R\]",r"代入得 \(\omega^2=4\pi^2L(N_1^2-N_2^2)/(Rt^2)\)。行星自转周期 \(T=2\pi/\omega=\sqrt{Rt^2/[L(N_1^2-N_2^2)]}\)，故 B 正确。", "pendulum-period","planet_rotation"),
q("homework",4,"钉子改变摆长的单摆","single-choice","D",r"单摆悬点为 O，O 正下方 P 有钉子。摆球从 A 静止释放，在 A、C 间小角摆动，振动图像如图。判断正确的是（　）。",[r"A. 单摆周期为 \(0.4\pi\,\mathrm s\)","B. OP 距离为 1.6 m",r"C. \(t=0.2\pi\,\mathrm s\) 时动能最大",r"D. 图中 \(x_1:x_2=2:1\)"],"钉子使左右两侧有效摆长不同；由图中两侧四分之一周期求长、短摆长，再用能量相同求两侧最大水平位移比。",r"\[T_L=0.8\pi,\ L=1.6\,\mathrm m;\qquad T_l=0.4\pi,\ l=0.4\,\mathrm m\]",r"系统不具有单一 \(0.4\pi\) 周期，A 错；\(OP=L-l=1.2\,\mathrm m\)，B 错；0.2π s 对应端点，动能为零，C 错。同一最低点速度决定两侧上升高度相同，小角度下 \(x\approx\sqrt{2lh}\)，故 \(x_1/x_2=\sqrt{L/l}=2\)，D 对。", "variable-pendulum","nail_pendulum",True),
q("homework",5,"单摆拉力时间图像","single-choice","B",r"摆球从端点 A 静止释放，力传感器记录拉力 F 随时间变化。图中拉力在 0.495 N 与 0.510 N 间周期变化，峰值间隔 \(0.2\pi\,\mathrm s\)。判断正确的是（　）。",["A. 摆长 0.1 m","B. 摆球质量 0.05 kg",r"C. 单摆周期 \(0.2\pi\,\mathrm s\)","D. 最大速度 0.2 m/s"],"拉力每个摆动周期出现两个峰，因此先由拉力周期求单摆周期和摆长；质量不能把端点拉力直接当作重力，而应联立端点、最低点的动力学方程和机械能关系。",r"\[T=2T_F=0.4\pi\,\mathrm s,\quad L=g\left(\frac{T}{2\pi}\right)^2=0.40\,\mathrm m\]\[F_{\min}=mg\cos\alpha,\quad F_{\max}=mg+\frac{mv^2}{L},\quad v^2=2gL(1-\cos\alpha)\]",r"由后三式消去 \(v\) 和 \(\alpha\)，得 \(F_{\max}=3mg-2F_{\min}\)，所以 \(mg=(0.510+2\times0.495)/3=0.500\,\mathrm N\)，\(m=0.050\,\mathrm{kg}\)，B 正确。拉力周期不是单摆周期，C 错；摆长为 \(0.40\,\mathrm m\)，A 错。最低点有 \(0.510-0.500=0.050v^2/0.40\)，解得 \(v\approx0.283\,\mathrm{m/s}\)，不是 \(0.2\,\mathrm{m/s}\)，D 错。因此答案为 B。", "pendulum-force","tension_graph",True),
q("homework",6,"多单摆共振实验","single-choice","B",r"驱动摆 B 摆动后，A、C、D、E 均做受迫振动，且 \(L_B=L_D>L_A>L_C>L_E\)。稳定后判断正确的是（　）。",["A. B 只传递振动形式，不传递能量",r"B. \(A_D>A_E\)","C. A 多次通过同一位置时速度和加速度都一定相同",r"D. \(T_B=T_D>T_A>T_C>T_E\)"],"受迫振动稳定后各摆频率均等于驱动力频率；固有频率最接近驱动频率者振幅最大。",r"\[f_A=f_C=f_D=f_E=f_{驱}=f_B,\qquad L_D=L_B\Rightarrow f_{0D}=f_B\]",r"绳传递能量，A 错。D 与 B 等长而接近共振，D 振幅大于 E，B 对。A 通过同一位置时加速度相同但速度方向可能相反，C 错。各受迫摆周期相同，D 错。", "forced-vibration","multi_pendulum",True),
q("homework",7,"偏心轮驱动弹簧振子","single-choice","D",r"圆盘上的偏心小圆柱驱动 T 形支架，使下方弹簧振子做受迫振动。自由振动图像周期为 4 s。判断正确的是（　）。",["A. 小球振动周期始终为 4 s",r"B. \(t=2\sim3\,\mathrm s\) 小球向上且动能增大",r"C. 圆盘 60 r/min 时稳定振动周期为 2 s",r"D. 圆盘 10 r/min 时适当增大转速可增大振幅"],r"稳定受迫振动周期由圆盘转速决定；自由图像给出固有频率 \(f_0=0.25\,\mathrm{Hz}\)。",r"\[T_0=4\,\mathrm s,\quad f_0=0.25\,\mathrm{Hz};\qquad 10\,\mathrm{r/min}=\frac16\,\mathrm{Hz}\]",r"A 错。2～3 s 从平衡位置到正端点，动能减小，B 错。60 r/min 为 1 Hz，稳定周期 1 s，C 错。10 r/min 的驱动频率低于固有频率，适当增速使其靠近 0.25 Hz，振幅增大，D 对。", "forced-vibration","eccentric_drive",True),
q("homework",8,"单摆拉力图像复核","multiple-choice","AC",r"单摆从端点 A 静止释放，拉力图像如图。判断正确的是（多选）（　）。",[r"A. 当 \(\theta<5^\circ\) 时，增大 \(\theta\)，周期近似不变","B. 小球质量为 0.10 kg",r"C. 最低点速度约为 \(0.283\,\mathrm{m/s}\)","D. 重力与拉力的合力充当单摆回复力"],r"先由拉力图像的周期求单摆周期和摆长；再联立端点拉力、最低点径向动力学和机械能关系，不能把端点拉力直接当作重力。回复力只取重力沿圆弧切线方向的分量。",r"\[T_F=0.2\pi\,\mathrm{s},\quad T=2T_F=0.4\pi\,\mathrm{s},\quad L=0.40\,\mathrm m\]\[F_{\min}=mg\cos\theta,\quad F_{\max}=mg+\frac{mv^2}{L},\quad v^2=2gL(1-\cos\theta)\]",r"A：小角度条件下 \(T=2\pi\sqrt{L/g}\) 与振幅近似无关，故 A 正确。由三式消元可得 \(F_{\max}=3mg-2F_{\min}\)，所以 \(mg=(0.510+2\times0.495)/3=0.500\,\mathrm N\)，\(m=0.050\,\mathrm{kg}\)，B 错。最低点处 \(0.510-0.500=0.050v^2/0.40\)，得 \(v^2=0.080\)，即 \(v\approx0.283\,\mathrm{m/s}\)，C 正确。重力与拉力的合力还包含径向向心分量，不能整体作为切向回复力，D 错。因此答案为 \(\mathrm{AC}\)。", "pendulum-force","tension_graph_audit",True),
q("homework",9,"单摆共振曲线比较","multiple-choice","BC",r"A、B、C 三摆满足 \(L_A=L_B<L_C\)；M、N 两单摆的共振峰分别在 \(f_0\)、\(2f_0\)。判断正确的是（多选）（　）。",["A. C 球固有频率最大","B. A 驱动时，稳定后 B 的振幅大于 C",r"C. 同地时 M、N 摆长之比为 \(4:1\)",r"D. 等长异星时 M、N 所在星球重力加速度之比为 \(4:1\)"],r"单摆固有频率满足 \(f_0\propto\sqrt{g/L}\)；受迫振动在驱动频率接近固有频率时振幅最大。",r"\[f_0=\frac1{2\pi}\sqrt{\frac gL}\]",r"C 摆更长，固有频率更小，A 错。B 与驱动摆 A 等长而共振，振幅大于 C，B 对。同地 \(L_M/L_N=(f_N/f_M)^2=4\)，C 对。等长时 \(g_M/g_N=(f_M/f_N)^2=1/4\)，D 错。", "pendulum-resonance","resonance_compare",True),
q("homework",10,"调谐质量阻尼器","multiple-choice","AC",r"台北 101 的调谐质量阻尼器悬挂于楼体上方，建筑摇晃时可减小楼体振幅。判断正确的是（多选）（　）。",["A. 阻尼器做受迫振动，频率与大楼振动频率相同","B. 阻尼器与大楼摆动幅度相同","C. 阻尼器摆动方向始终与大楼相反","D. 阻尼器摆幅不受风力大小影响"],"按题干采用调谐质量阻尼器的教材理想模型：阻尼器受楼体驱动做受迫振动，并通过与楼体反向摆动产生反作用力来削弱楼体振幅。",r"\[f_{阻尼器}=f_{楼体},\qquad \Delta\varphi\approx\pi\]",r"A：稳定受迫振动的频率等于驱动力频率，因此阻尼器与大楼振动频率相同，A 正确。B：二者质量和系统参数不同，摆幅不要求相同，B 错。C：题干已明确阻尼器在建筑物摇晃时往反方向摆动；在本题采用的理想调谐状态下，二者近似反相，C 正确。D：风力大小决定外界驱动力大小，会影响稳态振幅，D 错。因此按原题语境答案为 \(\mathrm{AC}\)。", "damped-forced","tuned_mass_damper",True),
q("homework",11,"阻尼振动图像","multiple-choice","BC",r"弹簧振子做阻尼振动，图像上 A、B 两点连线与横轴平行。判断正确的是（多选）（　）。",["A. A、B 时刻动能相等","B. A、B 时刻势能相等","C. A 时刻机械能大于 B 时刻机械能","D. 从 A 到 B 振动频率越来越小"],"A、B 位移相同，所以弹性势能相同；阻尼力持续做负功，机械能随时间衰减。",r"\[E_p=\frac12kx^2,\qquad \frac{\mathrm dE}{\mathrm dt}<0\]",r"位移相同使势能相等，B 对。由于 A 早于 B 且机械能更大，在相同势能下 A 的动能更大，A 错、C 对。欠阻尼振动的频率在参数不变时近似恒定，并非越来越小，D 错。", "damped-vibration","damped_graph",True),
]

IMAGE_KEYS = {"course-01","course-04","course-05","course-06","course-09",*(f"homework-{n:02d}" for n in (1,2,4,5,6,7,8,9,10,11))}


def make_problem(row):
    prefix = "course" if row["group"] == "course" else "hw"
    pid = f'autumn16_pendulum_{prefix}_{row["n"]:02d}'
    label = ("课" if prefix == "course" else ("单" if row["n"] <= 7 else "多")) + str(row["n"])
    answer_latex = row["answer"] if row["kind"] in ("calculation", "fill-in") else r"\(\boxed{\text{" + row["answer"] + r"}}\)"
    steps = [
        {"stepId": 1, "title": "条件提取与解题思路", "content": row["thinking"]},
        {"stepId": 2, "title": "对应公式", "content": row["formula"]},
        {"stepId": 3, "title": "完整推导与逐项判断", "content": row["derivation"]},
        {"stepId": 4, "title": "答案", "content": answer_latex},
    ]
    p = {
        "id": pid, "chapter": CHAPTER, "title": f'{label}-{row["title"]}', "type": row["kind"],
        "question": row["stem"], "options": row["options"], "answer": row["answer"],
        "analysis": {"title": "解析", "sharedThinking": row["thinking"], "sharedFormula": row["formula"]},
        "analysisPresentation": {"collapseEachStep": True, "optionMode": "shared-solution"}, "steps": steps,
        "knowledge": ["单摆与受迫振动", row["title"]],
        "practice": {
            "title": f'进阶近似题：{row["title"]}的模型迁移',
            "question": f'在“{row["title"]}”的核心模型上改变重力场、阻尼、驱动频率或几何约束，判断关键物理量如何变化，并完成必要的定量推导。',
            "answer": "先识别自由振动或受迫振动，再由固有频率、驱动频率、阻尼和几何约束确定周期、振幅与相位关系。",
            "thinking": "这不是简单换数字：先确认系统的有效摆长、等效重力和驱动来源，再判断是否接近共振以及是否需要分阶段建模。",
            "difficulty": "equal-or-higher"
        },
        "animation": {
            "enabled": True, "level": "animated", "type": "shm_model", "variant": row["variant"],
            "playable": True, "interactive": True, "notes": f'按“{row["title"]}”展示运动过程与对应图像。',
            "params": {"amplitude": {"label": "振幅", "value": 24, "min": 8, "max": 40, "step": 2, "unit": "°"}, "period": {"label": "周期", "value": 4, "min": 1, "max": 8, "step": 0.5, "unit": "s"}},
            "timeline": {"duration": 8, "loop": False}
        },
        "taxonomy": {
            "module": "机械振动", "topic": CHAPTER, "modelId": "pendulum-forced-vibration", "modelName": "单摆与受迫振动",
            "familyId": "pendulum-" + row["family"], "familyName": row["family"], "role": "母题" if prefix == "course" else "条件变式",
            "difficulty": 3 if prefix == "course" else 4, "variantLevel": "L2" if prefix == "course" else "L3",
            "skills": ["单摆周期", "受迫振动与共振"], "prerequisites": ["简谐运动", "机械能守恒"]
        }
    }
    if row["exception"]:
        p["sourceAudit"] = {"exception": row["exception"]}
    image_key = ("course" if prefix == "course" else "homework") + f'-{row["n"]:02d}'
    if image_key in IMAGE_KEYS:
        p["images"] = [{"src": f'assets/problem-images/autumn-lesson16/{image_key}.webp', "alt": row["title"] + "原题印刷配图"}]
    return p


def rebalance_review(problem):
    """Keep global A/B/C/D review answers balanced without changing content."""
    target = REVIEW_ANSWER_OVERRIDES.get(problem["id"])
    review = problem.get("learningCycle", {}).get("review", {})
    current = review.get("answer")
    if not target or not current or current == target:
        return
    options = review.get("options", [])
    current_option = next((item for item in options if item.get("value") == current), None)
    target_option = next((item for item in options if item.get("value") == target), None)
    if current_option is None or target_option is None:
        return
    current_payload = {key: value for key, value in current_option.items() if key != "value"}
    target_payload = {key: value for key, value in target_option.items() if key != "value"}
    current_option.clear(); current_option.update({"value": current, **target_payload})
    target_option.clear(); target_option.update({"value": target, **current_payload})
    review["answer"] = target


def main():
    entries = json.loads(INDEX.read_text(encoding="utf-8"))["problems"]
    entries = [e for e in entries if not e["id"].startswith("autumn16_pendulum_")]
    for row in ROWS:
        problem = make_problem(row)
        path = OUT / (problem["id"] + ".json")
        if path.exists():
            old = json.loads(path.read_text(encoding="utf-8"))
            for key in PRESERVE:
                if key in old:
                    problem[key] = old[key]
        rebalance_review(problem)
        path.write_text(json.dumps(problem, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        entries.append({"id": problem["id"], "file": path.name})
    INDEX.write_text(json.dumps({"problems": entries}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    guides = json.loads(GUIDES.read_text(encoding="utf-8"))
    guides["chapters"][CHAPTER] = {
        "overview": "从单摆的等时性与周期公式出发，研究变长摆、受迫振动、共振调谐和阻尼振动，并把简谐运动模型迁移到地球隧道与列车上坡等系统。",
        "laws": ["小角单摆周期只由摆长与等效重力决定。", "稳定受迫振动频率等于驱动力频率。", "驱动频率接近固有频率时出现共振，阻尼使机械能持续衰减。"],
        "formulas": [
            {"title": "单摆周期", "latex": r"\[T=2\pi\sqrt{\frac{L}{g_{效}}}\]", "note": "适用于小角度振动。"},
            {"title": "受迫振动频率", "latex": r"\[f_{稳态}=f_{驱}\]", "note": "固有频率主要决定振幅响应。"},
            {"title": "共振条件", "latex": r"\[f_{驱}\approx f_0\]", "note": "阻尼越小，共振峰通常越尖锐。"}
        ]
    }
    GUIDES.write_text(json.dumps(guides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"imported {len(ROWS)} problems into {CHAPTER}")


if __name__ == "__main__":
    main()
