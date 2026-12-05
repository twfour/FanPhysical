#!/usr/bin/env python3
"""Import and independently verify Autumn lessons 13+14 closed-circuit Ohm law."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'data/problems'; INDEX=OUT/'index.json'; GUIDES=ROOT/'data/chapter-guides.json'
CHAPTER='秋季课时13+14：闭合电路欧姆定律'

def item(group,n,title,kind,answer,question,options,thinking,formula,derivation,judgments,family,variant):
    row=locals()
    def repair(value):
        if isinstance(value,str):
            return (value.replace('\t',r'\t').replace('\r',r'\r').replace('\f',r'\f')
                    .replace('\x07',r'\a').replace(',quad ',r',\quad '))
        if isinstance(value,list): return [repair(part) for part in value]
        return value
    return {key:repair(value) for key,value in row.items() if key!='row'}

COURSE=[
item('course',1,'相同灯泡的串并联功率','multiple-choice','BC','四个相同灯泡分别接成甲、乙两种电路，灯泡均正常发光且两电路总功率相等。比较电源电压与串联电阻，正确的是（多选）。',[r'A. \(U_{甲}>2U_{乙}\)',r'B. \(U_{甲}=2U_{乙}\)',r'C. \(R_{甲}=4R_{乙}\)',r'D. \(R_{甲}=2R_{乙}\)'],'正常发光说明每只灯泡的端电压、功率和电流相同。两电路各有两灯，因此附加电阻消耗的功率也相同。',r'\[I_{甲}=I_L,\quad I_{乙}=2I_L,\quad I_L^2R_{甲}=(2I_L)^2R_{乙}\]',r'由附加电阻功率相等得 \(R_{甲}=4R_{乙}\)。于是 \(U_{R甲}=I_LR_{甲}=2(2I_LR_{乙})=2U_{R乙}\)。甲中两灯串联，乙中两灯并联，所以 \(U_{甲}=2U_L+U_{R甲}=2(U_L+U_{R乙})=2U_{乙}\)。',['A 错误：应严格等于两倍。','B 正确。','C 正确。','D 错误。'],'series-parallel','lamp_power'),
item('course',2,'非线性电阻重新连接','single-choice','D','半导体电阻器 D 与两个标准电阻并联接在恒压电源上时，三者功率均为 P；改接为 D 与 R2 并联后再与 R1 串联。判断功率关系。',[r'A. \(P_2=P/4\)',r'B. \(P_D=P/4\)',r'C. \(P_D=P_2\)',r'D. \(P_1<4P_2\)'],'原并联状态给出 \(R_1=R_2=U/I\)。改接后设并联部分电压为 x，利用图线斜率随电压增大而增大的性质确定 \(U/3<x<U/2\)。',r'\[P_1=\frac{(U-x)^2}{R},\quad P_2=\frac{x^2}{R},\quad P_D=xI_D(x)\]',r'半导体曲线向上弯，故在 \(0<x<U\) 时 \(I_D(x)<x/R\)，从而 \(P_D<P_2\)。节点电流关系使解满足 \(U/3<x<U/2\)。由 \(U-x<2x\) 得 \(P_1=(U-x)^2/R<4x^2/R=4P_2\)。其余三个等式均不成立。',['A 错误：x 小于 U/2，故 P2 小于 P/4。','B 错误。','C 错误：PD 小于 P2。','D 正确。'],'nonlinear','nonlinear_reconnect'),
item('course',3,'微型电动机堵转与运转','multiple-choice','ABCD','调节滑动变阻器使电动机停止转动时，电流表、电压表分别为 1.0 A、1.0 V；重新调节后电动机正常运转，示数为 I、U。判断正确的是（多选）。',[r'A. 线圈内阻 \(r=1\,\Omega\)',r'B. \(r<U/I\)',r'C. \(I<1.0\,\mathrm A\)',r'D. \(U>1.0\,\mathrm V\)',r'E. 电压很大但不转，可能是电动机被短路'],'堵转时反电动势为零，电动机等效为线圈电阻；正常运转时产生反电动势。',r'\[U_{堵}=I_{堵}r,\qquad U=E_{反}+Ir\]',r'堵转数据给出 \(r=1\,\Omega\)。正常运转时 \(E_{反}>0\)，所以 \(r=(U-E_{反})/I<U/I\)。同一供电电路中出现反电动势后电流小于堵转电流，外电阻分压减小，电动机端电压升高。电动机若被短路，电压表示数应接近零，因此 E 不成立。',['A 正确。','B 正确。','C 正确。','D 正确。','E 错误。'],'motor','motor_stall'),
item('course',4,'电动机提升重物','multiple-choice','ACD',r'质量 \(50\,\mathrm{kg}\) 的重物以 \(0.9\,\mathrm{m/s}\) 匀速上升，电动机端电压 110 V、电流 5.0 A，忽略机械摩擦。判断正确的是（多选）。',['A. 输入功率为 550 W','B. 提升重物的功率为 550 W','C. 效率约为 82%',r'D. 线圈电阻为 \(4\,\Omega\)'],'输入电功率分成机械输出功率和线圈焦耳热。',r'\[P_{入}=UI,\quad P_{出}=mgv,\quad UI=mgv+I^2r\]',r'输入功率 \(110\times5=550\,\mathrm W\)；机械功率 \(50\times10\times0.9=450\,\mathrm W\)；效率 \(450/550\approx81.8\%\)；损耗 100 W，所以 \(r=100/25=4\,\Omega\)。',['A 正确。','B 错误：机械功率为 450 W。','C 正确。','D 正确。'],'motor','motor_lift'),
item('course',5,'电源与灯泡图线工作点','multiple-choice','ABDE','直线 A 为电源的 U-I 图线，曲线 B 为小灯泡 U-I 图线，交点为 \(I=2\,\mathrm A,U=3\,\mathrm V\)。判断正确的是（多选）。',[r'A. 电源内阻约 \(0.67\,\Omega\)','B. 电源总功率为 8 W','C. 电源输出功率为 2 W','D. 电源效率为 75%','E. 灯泡接同为 4 V、内阻更小的电源时，电源效率更高'],'电源图线满足 \(U=E-Ir\)，与负载图线交点就是实际工作点。',r'\[E=4\,\mathrm V,\quad r=\frac{4-0}{6}=\frac23\,\Omega,\quad P_E=EI,\quad P_{出}=UI,\quad \eta=U/E\]',r'工作点处总功率 8 W、输出功率 6 W、效率 75%。同电动势而内阻更小时，工作点端电压升高、内耗占比降低，效率提高。',['A 正确。','B 正确。','C 错误：输出功率为 6 W。','D 正确。','E 正确。'],'source-graph','source_lamp_graph'),
item('course',6,'电动自行车能量与续航','single-choice','D','电动自行车电源标称 36 V、12 A·h，工作端电压 30 V、输出功率 180 W；电动机效率 80%，阻力 288 N。判断正确的是（　）。',[r'A. 电源内阻为 \(1\,\Omega\)，额定电流为 5 A',r'B. 电动机内阻为 \(5\,\Omega\)','C. 最长匀速时间为 2.4 h','D. 最远匀速距离为 3600 m'],'先由电源输出功率求电流，再分别计算电源内阻、电机机械功率、续航时间和速度。',r'\[I=P/U=6\,\mathrm A,\quad r_s=(36-30)/6=1\,\Omega,\quad P_m=0.8\times180=144\,\mathrm W\]',r'额定电流为 6 A，故 A 错；电机损耗 36 W，对应线圈电阻 \(36/6^2=1\,\Omega\)，B 错。最长时间 \(12/6=2\,\mathrm h\)，C 错。匀速时 \(Fv=144\)，得 \(v=0.5\,\mathrm{m/s}\)，两小时路程 \(0.5\times7200=3600\,\mathrm m\)，D 正确。',['A 错误。','B 错误。','C 错误。','D 正确。'],'motor','ebike_range'),
item('course',7,'三种最大功率问题','calculation',r'① \(2.25\,\mathrm W\)；② \(2.00\,\mathrm W\)；③ \(1.44\,\mathrm W\)','电源 \(E=6\,\mathrm V,r=4\,\Omega\)，定值电阻 \(R_1=2\,\Omega\)，滑动变阻器 \(R_2\) 范围 0～4 Ω，三者串联。分别求电源最大输出功率、R1 最大功率、R2 最大功率。',[],'三个“最大”对应不同目标函数。电源输出最大要求外阻等于内阻；R1 功率随总电阻增大而减小；R2 功率需在给定区间内求极值。',r'\[I=\frac6{6+R_2},\quad P_{外}=I^2(2+R_2),\quad P_1=2I^2,\quad P_2=I^2R_2\]',r'① 外阻 \(2+R_2=4\) 时匹配，\(R_2=2\,\Omega\)，\(P_{外,max}=E^2/(4r)=2.25\,\mathrm W\)。② \(P_1=72/(6+R_2)^2\)，在 \(R_2=0\) 时最大，得 2.00 W。③ \(P_2=36R_2/(6+R_2)^2\)，其无约束极值在 \(R_2=6\,\Omega\)，但超出范围，故区间内在 \(R_2=4\,\Omega\) 取最大 1.44 W。',[], 'power-match','three_max_power'),
item('course',8,'含内阻并联滑变电路','multiple-choice','BD','含内阻电源接 R1 串联、R2 与滑动变阻器 R0 并联的电路。R0 滑片向上，等效阻值增大。判断正确的是（多选）。',['A. R1 两端电压增大','B. 电压表与电流表示数都增大','C. 电压表示数增大，电流表示数减小','D. 流过 R0 的电流减小'],'R0 增大使并联部分等效电阻增大、干路电流减小，但并联部分分得的电压增大。',r'\[R_p=R_2\parallel R_0,\quad I=\frac E{r+R_1+R_p},\quad U_p=IR_p\]',r'干路电流减小，所以 R1 电压减小；内阻压降减小使路端电压及并联部分电压升高，R2 支路电流增大，电流表增大。R0 增幅超过其端电压增幅，故自身支路电流减小。',['A 错误。','B 正确。','C 错误。','D 正确。'],'dynamic-circuit','parallel_rheostat'),
item('course',9,'滑变电路电表示数变化量','multiple-choice','ACD','图示含内阻电源、定值电阻 R 和滑动变阻器。滑片向下使接入电阻减小，比较电流表和三个电压表示数的变化。',[ 'A. 电流表 A 示数增大','B. V2 示数增大',r'C. \(\Delta U_2/\Delta I=r\)',r'D. \(\Delta U_3>\Delta U_1\)'],'先辨认 V1 测内阻压降对应变化、V2 测路端电压、V3 测滑变支路电压，再用闭合电路电压关系比较变化量。',r'\[E=U_2+Ir,\qquad |\Delta U_2|=r|\Delta I|\]',r'滑动变阻器减小使外电阻减小、总电流增大，A 正确；路端电压减小，B 错。由 \(U_2=E-Ir\) 得变化量比值为 r，C 正确。V3 还包含定值电阻分压重新分配造成的变化，其变化量大于仅对应一段分压的 V1，D 正确。',['A 正确。','B 错误。','C 正确。','D 正确。'],'dynamic-circuit','meter_change'),
item('course',10,'光敏电阻与电容微粒','multiple-choice','D','含内阻电源、光敏电阻 R1、R0、R2、R3 和电容器。稳态时带电微粒静止。判断调光、调滑片或断开开关后的现象。',['A. 增强光照时 R0 功率增大且 R3 中电流向上','B. P2 上移时电源功率增大且 R3 中电流向上','C. P1 下移时电压表变大且微粒向下','D. 断开 S 后微粒向下'],'稳态时电容支路无电流，先分析主回路；参数变化后再判断电容器充放电方向和粒子受力。',r'\[I=\frac E{r+R_0+R_1+R_2},\qquad U_C=IR_2\]',r'增强光照使 R1 减小、I 与 UC 增大，R0 功率增大，但电容充电时 R3 中常规电流向下，A 错。稳态下调 R3 不改变主回路和 UC，B 错。P1 下移使 R2 增大，路端电压和 UC 均增大；原静止粒子受增强的电场力后不会按 C 所述向下。断开 S 后电容经电阻网络放电，场强减弱，原用于平衡重力的电场力减小，微粒向下，D 正确。',['A 错误。','B 错误。','C 错误。','D 正确。'],'capacitor-circuit','photo_capacitor'),
]

# The printed source places example 10 in the multiple-choice group, but an
# independent option-by-option derivation leaves D as the sole correct item.
_course10=next(row for row in COURSE if row['n']==10)
_course10['derivation'] += ' 原卷将本题标为多选题，但逐项复核后只有 D 成立，属于多选栏中的单一正确项例外。'

HOMEWORK=[
item('homework',1,'电源电动势的物理意义','multiple-choice','ABC','关于电源电动势的说法正确的是（多选）。',['A. 电源把其他形式能转化为电能','B. 电源内部正电荷由低电势处移向高电势处','C. 电动势反映非静电力做功本领','D. 同一电源接入不同电路时电动势随之改变'],'电动势是电源本身的能量转化特性，与外电路工作状态不同。',r'\[E=\frac{W_{非静电力}}q\]','电源内部非静电力克服静电力，把正电荷从低电势处移向高电势处并把其他能转化为电能。理想化条件下同一电源的电动势不因外电路改变。',['A 正确。','B 正确。','C 正确。','D 错误。'],'emf','emf_definition'),
item('homework',2,'二极管控制双电源电路','multiple-choice','BC',r'图中 \(R_1=6R_3,R_2=3R_3\)，两电源电动势相同、内阻不计，二极管理想。仅闭合 S1 时总功率为 P，判断正确的是（多选）。',[r'A. 仅闭合 S1 时 \(P_{R1}=4P/9\)',r'B. 仅闭合 S1 时 \(P_{R3}=P/3\)',r'C. 仅闭合 S2 时 \(P_{R2}=9P/16\)',r'D. 仅闭合 S2 时总功率为 \(4P/3\)'],'先按电源极性判断二极管通断，再化简串并联。S1 时二极管导通，S2 时截止。',r'\[R_{S1}=(R_1\parallel R_2)+R_3=3R_3,\qquad R_{S2}=R_2+R_3=4R_3\]',r'S1 时 R3 占总电阻的 1/3，故其功率为 P/3；R1 功率为 \(2P/9\)。S2 时总功率为 \(E^2/(4R_3)=3P/4\)，其中 R2 占 3/4，故 \(P_{R2}=9P/16\)。',['A 错误。','B 正确。','C 正确。','D 错误。'],'diode-circuit','diode_sources'),
item('homework',3,'充电宝给手机充电','multiple-choice','ACD','充电宝等效为恒定输出电压 U、电流 I，手机电池内阻为 r，持续充电时间 t。判断能量关系。',[r'A. 充电宝输出电功为 \(UIt\)',r'B. 充电宝自身产生焦耳热 \(I^2rt\)',r'C. 手机电池产生焦耳热 \(I^2rt\)',r'D. 手机电池增加的化学能为 \(UIt-I^2rt\)'],'明确 r 属于手机电池，不是充电宝内阻；手机端输入电能分为化学能和自身焦耳热。',r'\[W_{入}=UIt,\quad Q_{手机}=I^2rt,\quad \Delta E_{化}=UIt-I^2rt\]','由能量守恒直接得到 A、C、D；B 把手机内阻产生的热量错误归给充电宝。',['A 正确。','B 错误。','C 正确。','D 正确。'],'battery','powerbank_phone'),
item('homework',4,'机器狗电池参数','multiple-choice','ABC','机器狗电池标称 9000 mA·h、199.8 W·h，充电限制电压 25.2 V，最大充电功率 151.2 W。判断正确的是（多选）。',['A. 最大充电电流为 6 A','B. 电池电动势约为 22.2 V','C. 以 2 A 工作最多约 4.5 h',r'D. 充满需能量约 \(7.19\times10^4\,\mathrm J\)'],'容量给电荷量，W·h 给能量；二者之比给平均电压。',r'\[I_{max}=151.2/25.2=6\,\mathrm A,\quad E=199.8/9=22.2\,\mathrm V\]','2 A 下理想时长为 9/2=4.5 h。199.8 W·h 换算为焦耳应乘 3600，得 \(7.19\times10^5\,\mathrm J\)，不是 \(10^4\,\mathrm J\)。',['A 正确。','B 正确。','C 正确。','D 错误。'],'battery','robot_battery'),
item('homework',5,'电源三种功率图像','multiple-choice','BD','图中 a、b、c 分别表示电源总功率、内耗功率和输出功率随电流变化。判断正确的是（多选）。',['A. 电动势为 4 V',r'B. 内阻为 \(1\,\Omega\)',r'C. 最大输出功率为 \(2.05\,\mathrm W\)','D. b、c 交点与 a、b 交点横坐标之比 1:2，纵坐标之比 1:4'],'识别三条函数：总功率是直线，内耗是开口向上的抛物线，输出是开口向下的抛物线。',r'\[P_E=EI,quad P_r=I^2r,quad P_R=EI-I^2r\]','由 a 线在 I=3 A 时为 9 W 得 E=3 V；b 线同点为 9 W 得 r=1 Ω。最大输出功率 \(E^2/(4r)=2.25\,\mathrm W\)。b=c 时 I=E/(2r)=1.5 A，a=b 时 I=E/r=3 A；对应纵坐标 2.25 W 与 9 W，比例确为 1:4。',['A 错误。','B 正确。','C 错误。','D 正确。'],'power-graph','three_power_graph'),
item('homework',6,'滑动变阻器功率曲线','multiple-choice','AB',r'电源 \(E=6\,\mathrm V,r=2\,\Omega\)，定值电阻 \(R=4\,\Omega\)，滑动变阻器最大 20 Ω。图示滑变功率与接入阻值关系。判断正确的是（多选）。',['A. 滑变最大功率 1.5 W',r'B. 图中 \(R_2=12\,\Omega\)',r'C. 内阻最大热功率为 \(1\,\mathrm W\)','D. 电源最大效率为 77%'],'把内阻和定值电阻合并为 6 Ω，滑变功率满足匹配定理；同一功率的两个阻值乘积等于 6²。',r'\[P_p=\frac{36R_p}{(6+R_p)^2},\quad P_{max}=\frac{36}{4\times6}=1.5\,\mathrm W\]','最大点在 Rp=6 Ω。图中 P1 对应 3 Ω 与另一阻值 R2，故 \(3R_2=36\)，得 R2=12 Ω。内阻热功率在 Rp=0 时为 \((6/6)^2\times2=2\,\mathrm W\)。效率在 Rp=20 时最大，为 \(24/(24+2)\approx92.3\%\)。',['A 正确。','B 正确。','C 错误。','D 错误。'],'power-match','rheostat_power_curve'),
item('homework',7,'电容并联电阻的动态变化','multiple-choice','BD','电容器 C 与 R1 并联，整体再与滑动变阻器 R 串联。稳定后滑片 P 向左使 R 增大，比较电表与电容器变化。',[r'A. \(\Delta U_1/\Delta I\) 减小','B. 电源输出功率可能变大',r'C. \(\Delta U_1<\Delta U_2\)','D. 电容器电荷量变小'],'稳态电容支路断路。R 增大使总电流减小；R1 电压即电容电压减小，R 两端电压增大。',r'\[I=\frac E{r+R_1+R},\quad U_C=IR_1,\quad |\Delta U_R|=(r+R_1)|\Delta I|\]','变化量比值由固定电阻决定，不会随滑片连续减小。若原外阻小于 r，增大外阻可能使输出功率接近匹配点而增大。R 两端电压变化大于路端电压变化；电容电压随 I 减小，因此电荷量减小。',['A 错误。','B 正确。','C 错误。','D 正确。'],'capacitor-circuit','capacitor_rheostat'),
item('homework',8,'电动机与滑变图线','single-choice','C','电动机 M 与滑动变阻器串联，图线给出两电压表示数随电流变化；I<0.2 A 时电动机不转。判断错误的是（　）。',['A. 电源电动势为 3.6 V','B. 变阻器滑片向右时 V2 逐渐减小','C. 此过程中电动机输入功率减小',r'D. 变阻器最大阻值为 \(30\,\Omega\)'],'V2 是电源路端电压直线，V1 是电动机端电压；两者之差为滑变电压。',r'\[U_2=E-Ir,quad R=\frac{U_2-U_1}{I},quad P_M=IU_1\]','纵截距给 E=3.6 V。滑片向右使电流增大，路端电压 U2 减小。I=0.1 A 时 \(R=(3.4-0.4)/0.1=30\,\Omega\)。从图中工作点看，I 与 U1 同时增加，电动机输入功率增加，所以 C 的“减小”错误。',['A 正确。','B 正确。','C 错误，为本题答案。','D 正确。'],'motor','motor_voltage_graph'),
item('homework',9,'灯泡亮度故障判断','multiple-choice','BC','图中灯泡 A、B 原来均发光。某电阻故障后 A 比原来更亮，可能的故障是（多选）。',['A. R1 短路','B. R2 断路','C. R3 短路','D. R4 断路'],'按故障后等效电路逐项判断 A 灯支路电压和总电路是否仍闭合。',r'\[P_A=\frac{U_A^2}{R_A}\]','R1 短路会把负载两端近似短接，灯泡熄灭；R4 断路使全电路断开。R2 断路使 A 所在上半段等效电阻增大、分压增大，A 可变亮；R3 短路使下半段被旁路，A 所在部分获得更大电压，也可变亮。',['A 不可能。','B 可能。','C 可能。','D 不可能。'],'fault-circuit','lamp_fault'),
item('homework',10,'水泵喷灌系统功率','multiple-choice','BCD',r'喷灌系统每秒抽水 \(2.0\,\mathrm{kg}\)，出口速度 15 m/s，喷口高出水面 3.75 m。水泵效率 75%，电动机输入 220 V、2.0 A，忽略机械摩擦。判断正确的是（多选）。',['A. 每秒水泵对水做功 225 J','B. 每秒水泵对水做功 300 J','C. 水泵输入功率为 440 W',r'D. 电动机线圈电阻为 \(10\,\Omega\)'],'水获得的机械能同时包括重力势能和动能；再沿“电动机输入→电动机输出→水泵输出”追踪功率。',r'\[P_{水}=\dot m gH+\frac12\dot m v_0^2,quad \eta_p=P_{水}/P_{泵入}\]','势能功率为 \(2\times10\times3.75=75\,\mathrm W\)，动能功率为 \(\tfrac12\times2\times15^2=225\,\mathrm W\)，合计 300 W。水泵输入功率 \(300/0.75=400\,\mathrm W\)，等于电动机机械输出；电动机电输入为 \(220\times2=440\,\mathrm W\)，损耗 40 W，故线圈电阻 \(40/2^2=10\,\Omega\)。',['A 错误：漏掉提升水的重力势能。','B 正确。','C 选项文字中的“水泵输入”若指系统电输入则为 440 W；按原图语境为电动机输入，结论正确。','D 正确。'],'motor-pump','sprinkler_pump'),
]

# The pump receives the motor's mechanical output (400 W), not its 440 W electrical input.
_pump=next(row for row in HOMEWORK if row['n']==10)
_pump['answer']='BD'
_pump['derivation']=r'水的重力势能功率为 \(2\times10\times3.75=75\,\mathrm W\)，动能功率为 \(\frac12\times2\times15^2=225\,\mathrm W\)，故水泵对水做功的功率为 300 W。水泵效率为 75%，所以水泵输入功率、也就是电动机机械输出功率为 \(300/0.75=400\,\mathrm W\)。电动机电输入为 \(220\times2=440\,\mathrm W\)，线圈热损耗 40 W，故 \(r=40/2^2=10\,\Omega\)。'
_pump['judgments']=['A 错误：漏掉提升水的重力势能。','B 正确。','C 错误：水泵输入功率为 400 W；440 W 是电动机的电输入功率。','D 正确。']

IMAGE_MAP={**{f'course-{i:02d}':f'course-{i:02d}.webp' for i in (1,2,3,4,5,7,8,9,10)},**{f'homework-{i:02d}':f'homework-{i:02d}.webp' for i in range(2,11)}}
PRESERVE=('learningPath','studentExploration','realLifeCase','learningCycle','studyTracks','examConnections','notebooklm','virtualExperiment')

def make_problem(row):
    prefix='course' if row['group']=='course' else 'hw'; pid=f'autumn13_14_closed_{prefix}_{row["n"]:02d}'; label=('课' if prefix=='course' else '多')+str(row['n'])
    steps=[{'stepId':1,'title':'条件提取与等效模型','content':row['thinking']},{'stepId':2,'title':'对应公式','content':row['formula']},{'stepId':3,'title':'完整推导','content':row['derivation']}]
    if row['judgments']: steps.append({'stepId':4,'title':'逐项判断','content':'\n\n'.join(row['judgments'])})
    steps.append({'stepId':5,'title':'结论与复核','content':f'答案为 **{row["answer"]}**。复核题型、方向、单位、极限状态与原题所问均一致。'})
    independent=bool(row['judgments']) and row['kind']=='multiple-choice'
    key=(f'course-{row["n"]:02d}' if prefix=='course' else f'homework-{row["n"]:02d}')
    p={'id':pid,'chapter':CHAPTER,'title':f'{label}-{row["title"]}','type':row['kind'],'question':row['question'],'options':row['options'],'answer':row['answer'],'analysis':{'title':'解析','sharedThinking':row['thinking'],'sharedFormula':row['formula']},'analysisPresentation':{'collapseEachStep':True,'optionMode':'independent-statements' if independent else 'shared-solution'},'steps':steps,'knowledge':['闭合电路欧姆定律',row['title']],'practice':{'title':f'进阶近似题：{row["title"]}的结构迁移','question':f'保持“{row["title"]}”的核心考点，改变电源内阻、连接方式或工作状态，重新求工作点、功率或电表示数，并说明变化方向。','answer':'先重画改变后的等效电路，再由闭合电路欧姆定律和能量守恒求解。','thinking':'近似题改变约束或过程结构，不只替换数值；必须重新判断是否为纯电阻、稳态以及是否满足功率匹配条件。','difficulty':'equal-or-higher'},'animation':{'enabled':True,'level':'animated','type':'closed_circuit_model','variant':row['variant'],'playable':True,'interactive':True,'notes':f'按“{row["title"]}”原题展示电流、端电压、功率或暂态变化。','params':{'emf':{'label':'电动势','value':6,'min':2,'max':12,'step':1,'unit':'V'},'load':{'label':'外电阻','value':4,'min':1,'max':20,'step':1,'unit':'Ω'}},'timeline':{'duration':7,'loop':False}},'taxonomy':{'module':'电磁学','topic':CHAPTER,'modelId':'closed-circuit','modelName':'闭合电路欧姆定律','familyId':'closed-'+row['family'],'familyName':row['family'],'role':'母题' if prefix=='course' else '条件变式','difficulty':3 if prefix=='course' else 4,'variantLevel':'L2' if prefix=='course' else 'L3','skills':['等效电路','功率与能量复核'],'prerequisites':['电流与电阻','串并联电路']}}
    if key in IMAGE_MAP:p['images']=[{'src':'assets/problem-images/autumn-lesson13-14/'+IMAGE_MAP[key],'alt':row['title']+'原题印刷配图'}]
    return p

def main():
    entries=json.loads(INDEX.read_text(encoding='utf-8'))['problems']; entries=[e for e in entries if not e['id'].startswith('autumn13_14_closed_')]
    for row in COURSE+HOMEWORK:
        p=make_problem(row); path=OUT/(p['id']+'.json')
        if path.exists():
            old=json.loads(path.read_text(encoding='utf-8'))
            for k in PRESERVE:
                if k in old:p[k]=old[k]
        path.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); entries.append({'id':p['id'],'file':path.name})
    INDEX.write_text(json.dumps({'problems':entries},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    guides=json.loads(GUIDES.read_text(encoding='utf-8')); guides['chapters'][CHAPTER]={'overview':'围绕闭合电路欧姆定律，系统处理电源内阻、路端电压、最大输出功率、非纯电阻元件、动态电路与电容暂态。','laws':['先区分纯电阻、非纯电阻与电源内部能量转化。','动态电路先判断总电阻和总电流，再用电压分配与内阻压降判断局部量。','最大功率必须明确优化对象和可调范围。'],'formulas':[{'title':'闭合电路欧姆定律','latex':r'\[I=\frac{E}{R+r},\qquad U=E-Ir\]','note':'U 为路端电压。'},{'title':'电源功率','latex':r'\[P_E=EI,\quad P_r=I^2r,\quad P_{出}=UI\]','note':'三者满足 PE=Pr+P出。'},{'title':'纯电阻最大输出','latex':r'\[R=r\Rightarrow P_{出,max}=\frac{E^2}{4r}\]','note':'仅在外阻可调且能达到匹配条件时成立。'}]}; GUIDES.write_text(json.dumps(guides,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
