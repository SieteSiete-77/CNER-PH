# CNER-PH
CNER-PH数据集示例
## 示例1
Input:患者因“反复咳嗽一月余，加重2天”入院，1月18日青霉素皮试阴性，予青霉素抗感染治疗。用药第二日下午出现发热，左手及手腕部出现少许皮疹，为片状丘疹及斑丘疹，伴瘙痒，考虑为青霉素所致，予停药，改用氨曲南抗感染、布洛芬退热、炉甘石外用，后皮疹消退，体温正常。</br>
Output:```患者因“反复<disorder>咳嗽</disorder><time_duration>一月余</time_duration>，加重<time_duration>2天</time_duration>”入院，<time_date>1月18日</time_date><test>青霉素皮试</test><measure>阴性</measure>，予<drug>青霉素</drug><method>抗感染治疗</method>。用药<time_point>第二日下午</time_point>出现<disorder>发热</disorder>，<anatomy>左手</anatomy>及<anatomy>手腕</anatomy>部出现少许<disorder>皮疹</disorder>，为<disorder>片状丘疹</disorder>及<disorder>斑丘疹</disorder>，伴<disorder>瘙痒</disorder>，考虑为<drug>青霉素</drug>所致，予停药，改用<drug>氨曲南</drug><method>抗感染</method>、<drug>布洛芬</drug><method>退热</method>、<drug>炉甘石</drug><route>外用</route>，后<disorder>皮疹</disorder>消退，<function>体温正常</function>。```

## 示例2
Input:患者因荨麻疹于2017年9月2日入我院门诊就诊，予润燥止痒胶囊2G BID治疗。</br>
Output:```患者因<disorder>荨麻疹</disorder>于<time_data>2017年9月2日<time_data>入我院门诊就诊，予<drug>润燥止痒胶囊</drug><measure>2G</measure><time_frequency>BID</time_frequency>治疗。```

## 示例3
Input:患者输二羟丙茶碱3分钟后出现胸闷气急、头晕。颈部及面部皮肤潮红，立即停用二羟丙茶碱，予以甲强龙40mg静推，后患者症状逐渐好转。</br>Output:```患者输<drug>二羟丙茶碱</drug><time_duration>3分钟后</time_duration>出现<disorder>胸闷气急</disorder>、<disorder>头晕</disorder>。<anatomy>颈部</anatomy>及<anatomy>面部</anatomy><disorder>皮肤潮红</disorder>，立即停用<drug>二羟丙茶碱</drug>，予以<drug>甲强龙</drug><measure>40mg</measure><route>静推</route>，后患者症状逐渐好转。```
