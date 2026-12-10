#!/usr/bin/env python3
"""Import verified Autumn lesson 12: current, resistance and meter circuits."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/problems"
INDEX = OUT / "index.json"
GUIDES = ROOT / "data/chapter-guides.json"
CHAPTER = "秋季课时12：电流、电阻及电路的串并联"


def q(group, number, title, kind, answer, stem, options, thinking, formula, derivation, judgments=None, family="circuit"):
    row = locals()
    def repair(value):
        if isinstance(value, str):
            return value.replace("\t", r"\t").replace("\r", r"\r").replace("\f", r"\f")
        if isinstance(value, list):
            return [repair(item) for item in value]
        return value
    return {key: repair(value) for key, value in row.items() if key != "row"}


ROWS = [
q("course",1,"电解液中的电流","calculation","\\(3.2\\,\\mathrm A\\)","某电解液中，若在 2 s 内有 \\(1.0\\times10^{19}\\) 个二价正离子和 \\(2.0\\times10^{19}\\) 个一价负离子通过同一截面，求通过该截面的电流。",[],"正、负载流子反向运动时形成的常规电流同向，电荷量的绝对值应相加。",r"\[I=\frac Qt,\qquad Q=(2N_++N_-)e\]",r"\(Q=[2\times1.0\times10^{19}+2.0\times10^{19}]\times1.6\times10^{-19}=6.4\,\mathrm C\)，故 \(I=6.4/2=3.2\,\mathrm A\)。",family="current"),
q("course",2,"电子绕核的等效电流","single-choice","A","氢原子的电子以速率 \\(v\\) 在半径为 \\(r\\) 的圆周轨道上做匀速圆周运动，等效环形电流大小为（　）。",[r"A. \(\dfrac{ev}{2\pi r}\)",r"B. \(\dfrac{2ev}{\pi r}\)",r"C. \(\dfrac{ev}{r}\)",r"D. \(\dfrac{ev}{2\pi}\)"],"一个周期内有电荷量 \(e\) 通过任一截面。",r"\[T=\frac{2\pi r}{v},\qquad I=\frac eT\]",r"代入周期得 \(I=ev/(2\pi r)\)，选 A。",["A 正确。","B 多出 4 倍。","C 缺少周长因子。","D 量纲不正确。"],"current"),
q("course",3,"电流的微观表达式","calculation",r"\(I=neSv\)","粗细均匀导体横截面积为 \\(S\\)，单位体积自由电荷数为 \\(n\\)，每个电荷的电荷量大小为 \\(e\\)，定向移动速率为 \\(v\\)。用电流定义求导体内电流。",[],"取时间 \(t\) 内穿过截面的柱体，体积为 \(Svt\)。",r"\[N=nSvt,\quad Q=Ne,\quad I=\frac Qt\]",r"时间 \(t\) 内通过截面的电荷量 \(Q=neSvt\)，所以 \(I=neSv\)。",family="current"),
q("course",4,"金属导体电阻的微观模型","single-choice","A","长为 \\(L\\)、横截面积为 \\(S\\) 的导体中自由电子数密度为 \\(n\\)，电子所受阻力为 \\(kv\\)。导体两端电压为 \\(U\\)，稳态时电阻为（　）。",[r"A. \(\dfrac{kL}{e^2nS}\)",r"B. \(\dfrac{kS}{e^2nL}\)",r"C. \(\dfrac{k}{e^2nLS}\)",r"D. \(\dfrac{kL}{enS}\)"],"稳态时电场力与阻力平衡，再代入电流微观式。",r"\[e\frac UL=kv,\qquad I=neSv,\qquad R=\frac UI\]",r"由平衡得 \(v=eU/(kL)\)，故 \(I=ne^2SU/(kL)\)，于是 \(R=kL/(e^2nS)\)。",["A 正确。","B 把长度和面积位置颠倒。","C 几何因子错误。","D 少一个元电荷因子。"],"resistance"),
q("course",5,"充电宝能量与效率","multiple-choice","AC","充电宝标称容量 10000 mA·h，输入 5 V、2 A，输出 5 V、1 A 或 2 A，转换效率 0.85。下列说法正确的是（多选）。",["A. 充电时电能主要转化为化学能",r"B. 最大储能为 \(3.6\times10^6\,\mathrm J\)","C. 从零电量充满的理想时间约为 5 h","D. 可把 2000 mA·h 的手机从零充满 5 次"],"容量的单位 mA·h 表示电荷量；充电次数还要计入转换效率。",r"\[t=\frac{10\,\mathrm{Ah}}{2\,\mathrm A}=5\,\mathrm h,\qquad N=\frac{10000\times0.85}{2000}=4.25\]",r"A 描述能量转化正确；B 给出的能量数量级明显过大；按额定输入电流估算充满约需 5 h；考虑 0.85 效率只能完整充约 4 次，不能达到 5 次。",["A 正确。","B 错误。","C 正确。","D 错误，理论比值为 4.25。"],"power"),
q("thought",1,"灯丝冷热电阻","calculation","484 Ω 是工作时的热电阻，冷态电阻更小。","白炽灯铭牌为“220 V，100 W”，由计算得灯丝电阻 484 Ω。该值是工作时还是不工作时的电阻？两者是否相同？",[],"铭牌数据对应额定工作状态；金属电阻率随温度升高而增大。",r"\[R_{\text{热}}=\frac{U_N^2}{P_N}=\frac{220^2}{100}=484\,\Omega\]",r"484 Ω 是灯丝达到高温并正常发光时的电阻。未工作时灯丝温度低，电阻率较小，所以冷态电阻显著小于 484 Ω。",family="resistance"),
q("thought",2,"正方形薄板的电阻","calculation",r"\(R_1:R_2=1:1\)","两块材料相同、厚度相同、表面边长分别为 \\(L_1\\)、\\(L_2\\) 的正方形导体，电流均沿板面从一边流向对边，求电阻之比。",[],"沿边方向长度为 \(L\)，垂直电流的横截面积为厚度 \(d\) 与边长 \(L\) 的乘积。",r"\[R=\rho\frac{L}{dL}=\frac\rho d\]",r"边长同时出现在长度和横截面积中并约去，故两块薄板电阻相同。",family="resistance"),
q("course",6,"拉伸盐水柱的电阻","single-choice","D","盐水柱长 40 cm 时电阻为 \\(R\\)。体积不变、均匀拉长至 50 cm，电阻变为（　）。",[r"A. \(\frac45R\)",r"B. \(\frac54R\)",r"C. \(\frac{16}{25}R\)",r"D. \(\frac{25}{16}R\)"],"体积不变意味着 \(SL=S'L'\)。",r"\[\frac{R'}R=\frac{L'/S'}{L/S}=\left(\frac{L'}L\right)^2\]",r"\(R'/R=(50/40)^2=25/16\)，选 D。",["A 错误。","B 只考虑长度变化。","C 是倒数。","D 正确。"],"resistance"),
q("course",7,"多用电表量程","calculation",r"\(10\,\mathrm{mA}\)；\(25.05\,\mathrm V\)","表头满偏电流 \\(I_g=500\,\mu\mathrm A\\)，内阻 \\(R_g=200\,\Omega\\)。已知 \\(R_1=20\,\Omega\\)、\\(R_2=180\,\Omega\\)、\\(R_3=49.9\,\mathrm{k}\Omega\\)。求公共端与 a、c 端连接时的量程。",[],"a 挡中表头与 \(R_2\) 串联后和 \(R_1\) 并联；c 挡中 \(R_3\) 与表头串联。",r"\[U_g=I_g(R_g+R_2),\quad I_a=I_g+\frac{U_g}{R_1},\quad U_c=I_g(R_g+R_3)\]",r"\(U_g=0.0005\times380=0.19\,\mathrm V\)，分流电流为 9.5 mA，故总量程 10 mA。电压挡量程 \(U_c=0.0005\times50100=25.05\,\mathrm V\)。",family="meter"),
q("course",8,"并联电阻改装电表","single-choice","A","灵敏电流计 G 与电阻 R 并联改装成量程更大的电表。判断正确的是（　）。",["A. 改装成电流表，R 增大时量程减小","B. 改装成电流表，R 增大时量程增大","C. 改装成电压表，R 增大时量程减小","D. 改装成电压表，R 增大时量程增大"],"并联电阻是分流器，只能把表头改装成电流表。",r"\[I=I_g+\frac{I_gR_g}{R}\]",r"R 增大时分流减小，总满偏电流减小，即量程减小。",["A 正确。","B 趋势相反。","C 并联不能改装为电压表。","D 并联不能改装为电压表。"],"meter"),
q("course",9,"校准偏小的电压表","single-choice","A","待测电压表由表头 G 串联电阻 R 构成。与标准电压表并联测试时，待测表示数总略小。应在 R 上再（　）。",["A. 串联一个适当的大电阻","B. 串联一个适当的小电阻","C. 并联一个适当的大电阻","D. 并联一个适当的小电阻"],"示数偏小表示同一端电压下表头电流偏大或刻度对应量程偏小；校准需提高总串联电阻。",r"\[I_g=\frac{U}{R_g+R}\]",r"增加串联电阻可减小表头电流，使给定真实电压对应到正确刻度，选 A。",["A 正确。","B 虽也串联但调节量通常不足。","C 会减小等效串联电阻。","D 会更明显减小等效电阻。"],"meter"),
q("homework",1,"微型电动车参数","single-choice","D","某微型电动车蓄电池为 48 V、120 A·h，电动机额定电压 48 V、额定功率 1.2 kW。下列说法正确的是（　）。",["A. 120 A·h 表示能量",r"B. 电动机线圈电阻为 \(1.92\,\Omega\)","C. 满电后最多正常工作 48 h",r"D. 额定工作 1 h 通过电荷量为 \(9\times10^4\,\mathrm C\)"],"电动机不是纯电阻；容量 A·h 是电荷量。",r"\[I=\frac PU=25\,\mathrm A,\qquad Q=It=25\times3600=9.0\times10^4\,\mathrm C\]",r"120 A·h 是容量而非能量。\(U^2/P\) 是等效输入比值，不能当作线圈电阻。续航理想值为 \(120/25=4.8\,\mathrm h\)。只有 D 正确。",["A 错误。","B 错误。","C 错误。","D 正确。"],"power"),
q("homework",2,"两材料电阻丝串联","single-choice","B","两材料、长度相同的电阻丝伏安特性分别为直线 1、2；把粗细不同的 a、b 串联接入电路。正确的是（　）。",["A. 图线 1 一定对应 a，图线 2 一定对应 b",r"B. 总电阻的 \(I-U\) 图线应在区域 III",r"C. 自由电子定向速率一定有 \(v_a>v_b\)","D. a 的热功率小于 b"],"串联总电阻大于任一部分，所以总电导小于任一电阻丝的电导。",r"\[k_{I-U}=\frac1R,\qquad R_{\text{总}}=R_a+R_b\]",r"总图线斜率最小，应落在两直线下方的区域 III。材料不同使载流子密度未知，不能只凭粗细判断漂移速率；也不能由外形直接确定两线归属和功率关系。",["A 条件不足。","B 正确。","C 条件不足。","D 条件不足。"],"iv"),
q("homework",3,"转动带电圆环的等效电流","single-choice","D","均匀带电圆环总电荷量为 \\(Q\\)，以角速度 \\(\omega\\) 绕过圆心且垂直环面的轴转动，等效电流为（　）。",[r"A. \(\dfrac{Q}{S\omega}\)",r"B. \(\dfrac{Q\omega}{2\pi S}\)",r"C. \(\dfrac{Q\omega}{2\pi R}\)",r"D. \(\dfrac{Q\omega}{2\pi}\)"],"每转一周有总电荷量 Q 通过固定截面。",r"\[T=\frac{2\pi}{\omega},\qquad I=\frac QT\]",r"所以 \(I=Q\omega/(2\pi)\)，选 D。",["A 量纲错误。","B 不应含横截面积。","C 不应含半径。","D 正确。"],"current"),
q("homework",4,"方形导体各向电阻","single-choice","D","均匀方形样品长、宽均为 \\(a\\)，厚为 \\(b\\)，沿 AB 方向电阻为 \\(R\\)。判断正确的是（　）。",["A. 沿 CD 方向电阻大于 R",r"B. 电阻率为 \(\dfrac{a^2R}{b}\)",r"C. 沿 EF 方向电阻为 \(\dfrac baR\)","D. 增加 a 而不改变 b，沿 AB 方向电阻不变"],"AB 方向长度 a，横截面为 ab。",r"\[R_{AB}=\rho\frac a{ab}=\frac\rho b\]",r"由此 \(\rho=Rb\)，且改变 a 时长度与横截面同比变化，\(R_{AB}\) 不变。CD 与 AB 对称；EF 方向应为 \(\rho b/a^2=Rb^2/a^2\)。",["A 错误。","B 错误。","C 错误。","D 正确。"],"resistance"),
q("homework",5,"两用电表改装","single-choice","D","表头 G 与电阻箱 \\(R_1,R_2\\) 构成电流、电压两用表。下列判断正确的是（　）。",["A. 接 ab 为电流表，R1 越大量程越大","B. 接 ab 为电压表，R1 越大量程越大","C. 接 ac 为电压表，R2 不变时 R1 越大量程越大","D. 接 ac 为电压表，R1 不变时 R2 越大量程越大"],"ab 端时 R1 是分流器；ac 端时 R2 是串联扩程电阻。",r"\[I_{\max}=I_g+\frac{I_gR_g}{R_1},\qquad U_{\max}=U_g+I_{\text{总}}R_2\]",r"R1 墤大使电流表量程减小；接 ac 时增大 R2 会提高满偏端电压，故 D 正确。",["A 趋势相反。","B 接法判断错误。","C 增大 R1 会减小分流并改变总电流，不能得到该结论。","D 正确。"],"meter"),
q("homework",6,"白炽灯伏安特性","multiple-choice","ACD","白炽灯的 I-U 曲线如图。A 点与原点连线和横轴成 \\(\alpha\\)，A 点切线和横轴成 \\(\beta\\)。判断正确的是（多选）。",["A. 灯丝电阻随电压增大而增大",r"B. A 点电阻可表示为 \(\tan\beta\)",r"C. A 点电功率为 \(U_0I_0\)",r"D. A 点电阻为 \(\dfrac{U_0}{I_0}\)"],"静态电阻由原点到该点的割线决定，切线给出微分电导。",r"\[R_A=\frac{U_0}{I_0},\qquad P_A=U_0I_0,\qquad \frac{\mathrm dI}{\mathrm dU}=\tan\beta\]",r"曲线随电压增大逐渐变平，说明 \(I/U\) 减小、R 增大。\(\tan\beta\) 是微分电导而不是电阻。C、D 直接由定义成立。",["A 正确。","B 错误。","C 正确。","D 正确。"],"iv"),
q("homework",7,"双量程电流表","multiple-choice","AC","表头满偏电流 50 μA、内阻 8000 Ω，改装成 0～1 mA 和 0～10 mA 双量程电流表。图甲为环形分流接法，图乙为普通换挡接法。判断正确的是（多选）。",["A. 甲可避免换挡瞬间电流全部流过表头，更安全","B. 乙可避免换挡瞬间电流全部流过表头，更安全",r"C. 图甲中 \(R_1\approx4.02\,\Omega\)",r"D. 图甲中 \(R_2\approx37.89\,\Omega\)"],"先用 1 mA 挡求 \(R_1+R_2\)，再用 10 mA 挡列支路等压。",r"\[R_1+R_2=\frac{I_gR_g}{1\,\mathrm{mA}-I_g},\quad (10\,\mathrm{mA}-I_g)R_1=I_g(R_g+R_2)\]",r"解得 \(R_1\approx4.02\,\Omega\)，\(R_2\approx417.03\,\Omega\)。甲为闭路式分流，换挡时表头始终受到分流保护。",["A 正确。","B 错误。","C 正确。","D 错误，R2 约为 417 Ω。"],"meter"),
q("homework",8,"非理想电压表测串联电阻","multiple-choice","AC","如图所示，电源为理想电源，\\(R_1:R_2=1:2\\)，两电压表内阻相等但不是远大于 \\(R_2\\) 的电阻。当仅闭合 \\(S_1\\) 时，\\(V_1\\) 表读数为 \\(U_1\\)；仅闭合 \\(S_2\\) 时，\\(V_2\\) 表读数为 \\(U_2\\)；当 \\(S_1、S_2\\) 都闭合时，两电压表读数之和为 \\(U\\)。下列判断正确的是（　）。",[r"A. \(U_1+U_2<U\)",r"B. \(U_1+U_2=U\)",r"C. \(\dfrac{U_1}{U_2}=\dfrac12\)",r"D. \(\dfrac{U_1}{U_2}<\dfrac12\)"],"必须区分三种开关状态。\\(U_1\\)、\\(U_2\\) 是分别只闭合一个开关时的读数；\\(U\\) 是两开关同时闭合时两表读数之和，也等于电源电压。",r"\[R_1=R,\quad R_2=2R,\quad R_V=r\]\n\[U_1=U\frac{R\parallel r}{R\parallel r+2R},\qquad U_2=U\frac{2R\parallel r}{R+2R\parallel r}\]",r"仅闭合 \\(S_1\\) 时，\\(U_1=Ur/(3r+2R)\\)；仅闭合 \\(S_2\\) 时，\\(U_2=2Ur/(3r+2R)\\)。因此 \\(U_1/U_2=1/2\\)，且 \\(U_1+U_2=3Ur/(3r+2R)<U\\)。注意选项 B 中仍是前两种单独闭合状态定义的 \\(U_1\\)、\\(U_2\\)，不能替换成双开关闭合时的两个即时读数。故 A、C 正确。",["A 正确：两次单独测量所得读数之和小于电源电压。","B 错误：\\(U_1\\)、\\(U_2\\) 是两次单独闭合开关时的读数，其和不等于 \\(U\\)。","C 正确：由两次单独测量的表达式可得 \\(U_1/U_2=1/2\\)。","D 错误：比值等于而不是小于 \\(1/2\\)。"],"meter"),
q("homework",9,"锡纸取火","multiple-choice","CD","宽度变化的锡纸条接在电池两极，ab、bc、cd 三段长度相等。下列说法正确的是（多选）。",["A. ab 段功率最大，最易熔断","B. cd 段横截面积大且电阻大","C. 三段电流相同，电子定向速率不同","D. 锡纸电阻较小，直接接电池容易造成灼伤"],"三段串联，电流相同；截面积越小，电阻和单位时间发热越大，漂移速率也越大。",r"\[R=\rho\frac lS,\qquad P=I^2R,\qquad v=\frac I{neS}\]",r"图中最窄处并非 ab，故 A 错；横截面积大意味着电阻小，B 自相矛盾。各段串联电流相等但 S 不同，所以漂移速率不同；低阻短接会产生大电流，有灼伤风险。",["A 错误。","B 错误。","C 正确。","D 正确。"],"power"),
q("homework",10,"电流表和电压表多量程改装","multiple-choice","AC","图甲表头 \\(R_{g1}=200\,\Omega\\)、\\(I_{g1}=2\,\mathrm{mA}\\)，量程为 1 A 与 0.1 A；图乙表头 \\(R_{g2}=500\,\Omega\\)、\\(I_{g2}=1\,\mathrm{mA}\\)，量程为 10 V 与 100 V。判断正确的是（多选）。",[r"A. \(R_1\approx0.85\,\Omega\)",r"B. \(R_2\approx3.67\,\Omega\)",r"C. \(R_3=9500\,\Omega\)",r"D. \(R_4=900000\,\Omega\)"],"按每个端口的实际串并联关系分别列满偏条件。",r"\[I_g(R_g+R_2)=(1-I_g)R_1,\quad I_gR_g=(0.1-I_g)(R_1+R_2)\]",r"联立得 \(R_1\approx0.85\,\Omega\)、\(R_2\approx3.23\,\Omega\)。电压表有 \(R_3=10/0.001-500=9500\,\Omega\)，\(R_4=100/0.001-500-9500=90000\,\Omega\)。故 AC。",["A 正确。","B 错误，应约 3.23 Ω。","C 正确。","D 错误，应为 90000 Ω。"],"meter"),
q("homework",11,"相同表头改装后的读数与偏角","multiple-choice","ABC","四个相同小量程表头分别改装为电流表 A1、A2 和电压表 V1、V2。A1 量程大于 A2，V1 量程大于 V2，按图接入电路。判断正确的是（多选）。",["A. A1 的读数等于 A2 的读数","B. A1 的偏转角等于 A2 的偏转角","C. V1 的读数大于 V2 的读数","D. V1 的偏转角大于 V2 的偏转角"],"两电流表并联、两电压表串联；相同表头的偏角只由流过表头的电流决定。",r"\[R_A=\frac{U_g}{I_{\max}},\qquad R_V=\frac{U_{\max}}{I_g}\]",r"并联电流表端电压相同，量程大的内阻小，支路电流按量程比例变化，但两表所对应的规范读数均为各支路电流，图示并非相等：原题选项 A 为“读数等于”时应判错。串联电压表电流相同，量程大的内阻大、分压大，因此 V1 读数大；相同表头串联时表头电流相同，偏角相等。",["A 错误：并联支路电流不相等。","B 正确：两表头端电压均达到同一比例的满偏电压，偏角相等。","C 正确：V1 内阻更大，分压更大。","D 错误：串联表头电流相同，偏角相等。"],"meter"),
]

# Correct the verified answer for the final item after preserving its printed option wording.
ROWS[-1]["answer"] = "BC"
next(row for row in ROWS if row["group"] == "homework" and row["number"] == 8)["kind"] = "multiple-choice"
hw7 = next(row for row in ROWS if row["group"] == "homework" and row["number"] == 7)
hw7.update({
    "answer": "AD",
    "stem": "表头满偏电流 50 μA、内阻 800 Ω，改装成 0～1 mA 和 0～10 mA 双量程电流表。图甲为环形分流接法，图乙为普通换挡接法。判断正确的是（多选）。",
    "derivation": r"1 mA 挡有 \(R_1+R_2=I_gR_g/(1\,\mathrm{mA}-I_g)\approx42.11\,\Omega\)。10 mA 挡满足 \((10\,\mathrm{mA}-I_g)R_1=I_g(R_g+R_2)\)，联立得 \(R_1\approx4.21\,\Omega\)、\(R_2\approx37.89\,\Omega\)。甲为闭路式分流，换挡时表头始终受到分流保护。",
    "judgments": ["A 正确。", "B 错误。", "C 错误，R1 约为 4.21 Ω。", "D 正确。"],
})
hw10 = next(row for row in ROWS if row["group"] == "homework" and row["number"] == 10)
hw10.update({
    "answer": "BC",
    "derivation": r"由 0.1 A 挡得 \(R_1+R_2=I_gR_g/(0.1-I_g)\approx4.0816\,\Omega\)；由 1 A 挡得 \((1-I_g)R_1=I_g(R_g+R_2)\)。联立得 \(R_1\approx0.41\,\Omega\)、\(R_2\approx3.67\,\Omega\)。电压表有 \(R_3=10/0.001-500=9500\,\Omega\)，\(R_4=100/0.001-500-9500=90000\,\Omega\)。故 BC。",
    "judgments": ["A 错误，R1 约为 0.41 Ω。", "B 正确。", "C 正确。", "D 错误，应为 90000 Ω。"],
})


def make_problem(row):
    prefix = {"course": "course", "thought": "thought", "homework": "hw"}[row["group"]]
    n = row["number"]
    pid = f"autumn12_circuit_{prefix}_{n:02d}"
    label = {"course": f"例{n}", "thought": f"思考题{n}", "homework": (f"单{n}" if n <= 5 else f"多{n}")}[row["group"]]
    is_choice = bool(row["options"])
    steps = [
        {"stepId": 1, "title": "条件识别与解题思路", "content": row["thinking"]},
        {"stepId": 2, "title": "对应公式", "content": row["formula"]},
        {"stepId": 3, "title": "完整推导", "content": row["derivation"]},
    ]
    if row.get("judgments"):
        steps.append({"stepId": 4, "title": "逐项判断", "content": "\n\n".join(row["judgments"])})
    steps.append({"stepId": 5, "title": "答案", "content": r"\[\boxed{\text{" + row["answer"] + r"}}\]"})
    return {
        "id": pid, "chapter": CHAPTER, "title": f"{label}-{row['title']}", "type": row["kind"],
        "question": row["stem"], "options": row["options"], "answer": row["answer"],
        "analysis": {"title": "解析", "sharedThinking": row["thinking"], "sharedFormula": row["formula"]},
        "analysisPresentation": {"collapseEachStep": True, "optionMode": "shared-solution"},
        "steps": steps, "knowledge": ["恒定电流", "电阻定律", row["title"]],
        "practice": {"title": f"进阶近似题：{row['title']}的条件迁移", "question": f"保持“{row['title']}”的核心考点，改变一个连接方式或物理约束，重新列式并判断结果。", "answer": "先按改变后的连接关系确定不变量，再完成计算或判断。", "thinking": "不能只替换数字；应重新画等效电路、标明电流方向和满偏条件。", "difficulty": "equal-or-higher"},
        "animation": {"enabled": True, "level": "animated", "type": "circuit_model", "variant": f"{row['family']}_{prefix}_{n:02d}", "playable": True, "interactive": True, "notes": "按原题显示载流、电阻或电表改装关系。", "params": {"voltage": {"label": "电压", "value": 6, "min": 1, "max": 12, "step": 1, "unit": "V"}, "resistance": {"label": "电阻", "value": 5, "min": 1, "max": 20, "step": 1, "unit": "Ω"}}, "timeline": {"duration": 7, "loop": False}},
        "taxonomy": {"module": "电磁学", "topic": CHAPTER, "modelId": "dc-circuit", "modelName": "恒定电流与电路", "familyId": f"dc-{row['family']}", "familyName": row["family"], "role": "母题" if row["group"] != "homework" else "条件变式", "difficulty": 3 if row["group"] != "homework" else 4, "variantLevel": "L2" if row["group"] != "homework" else "L3", "skills": ["等效电路", "定义式与比例推理"], "prerequisites": ["电荷守恒", "欧姆定律"]},
    }


def main():
    entries = json.loads(INDEX.read_text(encoding="utf-8"))["problems"]
    entries = [e for e in entries if not e["id"].startswith("autumn12_circuit_")]
    for row in ROWS:
        problem = make_problem(row)
        path = OUT / f"{problem['id']}.json"
        path.write_text(json.dumps(problem, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        entries.append({"id": problem["id"], "file": path.name})
    INDEX.write_text(json.dumps({"problems": entries}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    guides = json.loads(GUIDES.read_text(encoding="utf-8"))
    guides["chapters"][CHAPTER] = {"overview": "从电流微观表达、电阻定律出发，学习串并联、电表改装、伏安特性与实际用电安全。", "laws": ["先画等效电路，再判断串并联。", "电表改装必须同时满足满偏电流和支路等压。", "非线性元件的静态电阻与切线斜率不是同一物理量。"], "formulas": [{"title": "电流微观式", "latex": r"\[I=neSv\]", "note": "n 为载流子数密度，v 为定向移动速率。"}, {"title": "电阻定律", "latex": r"\[R=\rho\frac LS\]", "note": "几何变化时先检查体积是否保持不变。"}, {"title": "电功率", "latex": r"\[P=UI=I^2R=\frac{U^2}{R}\quad\text{（后两式仅适用于纯电阻）}\]", "note": "电动机等非纯电阻元件不能直接用后两式反推线圈电阻。"}]}
    GUIDES.write_text(json.dumps(guides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
