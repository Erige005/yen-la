#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "GameFramework/GameModeBase.h"
#include "NguoiDi.generated.h"

class UCameraComponent;

/** Nguoi di dao goc nhin thu nhat: WASD/mui ten, chuot, Shift chay, Space nhay, F1 hien fps. */
UCLASS()
class YENLA_API ANguoiDi : public ACharacter
{
	GENERATED_BODY()
public:
	ANguoiDi();
	virtual void Tick(float DeltaSeconds) override;
protected:
	virtual void BeginPlay() override;
	UPROPERTY(VisibleAnywhere) TObjectPtr<UCameraComponent> Cam;
	UPROPERTY(EditAnywhere) float DiBo = 170.f;
	UPROPERTY(EditAnywhere) float Chay = 480.f;
	UPROPERTY(EditAnywhere) float DoNhay = 0.12f;
	float NhipBuoc = 0.f;
	// -ThuNghiem: tu di qua cac diem, chup hinh, do fps roi thoat
	void ThuNghiem(float Dt);
	void DoiGio(int32 G);
	bool DiThu(float Dt);
	int32 Gio = 0;
	bool bThu = false;
	int32 Diem = -1;
	int32 Khung = 0;
	double Tong = 0.0;
	double Max = 0.0;
};

UCLASS()
class YENLA_API ACheDoDiDao : public AGameModeBase
{
	GENERATED_BODY()
public:
	ACheDoDiDao();
};
