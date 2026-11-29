# 출처 (한국어)

정본은 [sources.md](sources.md)다. 이 파일은 같은 내용을 사람이 읽도록 옮긴 것이다.

## 실제로 겪은 일

이 규칙들은 에이전트가 오너 한 사람을 도와 스킬 저장소 묶음을 만들면서 정했다. 그 과정에서 에이전트는 오너에게 결정을 자주 물었다.

규칙 두 개는 실제로 일어난 일에서 나왔다.

| 규칙 | 일어난 일 |
|---|---|
| 답을 어디에 쓰는지 묻는다 | 오너가 GitHub 프로필 링크 하나만 붙였다. 에이전트는 스킬 아홉 개를 설치했다. 오너는 그 스킬을 자기 판으로 다시 만들려던 것이었다. 결과를 어디에 쓰는지 물었다면 잡았을 일이다. |
| 질문마다 홀로 선다 | "PR 열고 머지할까요?"라는 질문이 무엇을 어디에 설치했는지 밝히지 않았다. 오너는 "어디에 설치?"라고 되물었다. |

나머지는 이유를 밝히고 미리 정했다.

| 규칙 | 이유 |
|---|---|
| 사용자에게는 보내는 일만 묻는다 | 사용자는 주제의 답을 쥐고 있지 않다. 물으면 짐작으로 답한다. |
| 질문 하나에 생각 하나 | 두 가지를 묶은 질문에는 절반만 답이 온다. 어느 절반인지도 알 수 없다. |
| 짧게 쓴다 | 따로 답하는 사람은 한 번만 읽는다. 긴 목록은 아래쪽부터 답이 빠진다. |
| 초안만 쓴다 | 문서를 다른 사람에게 보내는 일은 바깥으로 나가는 행동이다. 사용자가 정한다. |

## 읽은 자료

아래 절은 이 스킬을 만들려고 O'Reilly Learning에서 읽었다. 이 책은 소프트웨어 조직의 아키텍처 결정을 다룬다. 에이전트가 받는 사람 한 명에게 쓰는 질문지에 적용한 것은 이 스킬의 해석이다. 저자가 그렇게 주장하지는 않는다.

| 자료 | 읽은 절 | 이 스킬에서 쓰인 곳 |
|---|---|---|
| Andrew Harmel-Law, *Facilitating Software Architecture* (O'Reilly, 2024) | 4장 "The Architecture Advice Process": The Architecture Advice Process: One Rule, Two Advice-Offering Groups, and One Contract, The Architecture Advice Process Is Fast, Advice Is Suggested Direction Plus Reasoning, Advice Powers Up Option Makers and Decision Takers, Offering Advice Does Not Make You Accountable—Taking Decisions Does. | 조언은 영향을 크게 받는 사람과 전문성이 있는 사람에게 구한다. 그래서 받는 사람은 둘 중 하나다(1단계, [framing.md](framing.md)). 구하는 것은 허락이 아니라 조언이다. 결정을 내리는 사람이 책임을 지고, 조언 일부를 제쳐 둘 수 있다("허락이 아니라 조언" 규칙, [after.md](after.md)). 조언은 방향과 이유를 함께 담는다. 의견에는 "왜"가 없다. 그래서 선택 질문마다 "Why:" 줄을 남긴다([questions.md](questions.md), [template.md](template.md)). 결정을 알리는 일은 조언한 사람에게 돌아가 알리는 것이다(6단계, after.md). |
| Andrew Harmel-Law, *Facilitating Software Architecture* (O'Reilly, 2024) | 12장 "The Art of Deciding": Framing the Context, Excluding Is as Important as Including, Framing time, Questions That Improve Judgment Around Framing, Involve the Right Stakeholders, Don't Let the Frame Limit Your Creativity, Sharpen Context and Options with Advice, Taking the Decision. | 맥락은 안에 드는 것과 밖에 있는 것, 그리고 시간의 틀을 정한다([framing.md](framing.md), [template.md](template.md)의 Context 블록). 장에 실린 Joseph L. Badaracco의 질문 "What are the net, net consequences of all my options?"와 "What can we live with?"는 결과를 묻는 질문이 된다([questions.md](questions.md)). 쓸데없이 긴 이해관계자 목록은 결정이 너무 크다는 신호다(1단계, framing.md). "Am I considering only the seemingly obvious options?"는 "빠진 선택지가 있는가" 질문이 된다(questions.md, template.md). 가정을 현실과 대조하라는 대목이 있다. 영향받는 쪽이 반대할 것이라고 묻기 전에 짐작하지 말라는 것이다. 이는 "선택지를 미리 잘라내지 않는다"가 된다(questions.md). "보내기 전에" 결정을 다시 읽으라는 대목은 5단계의 다시 읽기가 된다. |

## 원본

Matt Pocock, [`mattpocock/skills`](https://github.com/mattpocock/skills)의 [`to-questionnaire`](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire)(MIT, `bbadaa6`). 남긴 것은 두 가지다. 주제가 아니라 보내는 일을 사용자에게 묻는 방식과, 맥락과 빈 답 줄을 갖춘 질문지 모양이다. 바꾼 것은 받는 사람 규칙(영향받는 사람 또는 전문가), 답을 어디에 쓰는지 묻는 질문, "Why:" 줄, 빠진 선택지 질문이다. 정해짐·열림·밖이라는 틀, 꼬리표를 단 다시 읽기, 답이 온 뒤 고리를 닫는 일도 더했다. 문장은 새로 썼다.

## 이웃 스킬

- [intent-interview](https://github.com/robfold/intent-interview): 답을 아는 사람이 사용자 자신일 때, 사용자가 무엇을 원하는지 찾는다.
- [one-word-one-thing](https://github.com/robfold/one-word-one-thing): `poke-holes`이 이미 분명한 계획을 질문으로 시험한다.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): 답이 모인 뒤 결정을 기록한다.
