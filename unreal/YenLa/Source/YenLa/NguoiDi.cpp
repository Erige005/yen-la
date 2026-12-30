#include "NguoiDi.h"
#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "InputCoreTypes.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "Misc/FileHelper.h"
#include "Engine/DirectionalLight.h"
#include "Engine/SkyLight.h"
#include "Components/SkyLightComponent.h"
#include "Components/LightComponent.h"
#include "EngineUtils.h"

ANguoiDi::ANguoiDi()
{
	PrimaryActorTick.bCanEverTick = true;
	GetCapsuleComponent()->InitCapsuleSize(28.f, 86.f);
	Cam = CreateDefaultSubobject<UCameraComponent>(TEXT("Cam"));
	Cam->SetupAttachment(GetCapsuleComponent());
	Cam->SetRelativeLocation(FVector(0.f, 0.f, 76.f));
	Cam->bUsePawnControlRotation = true;
	Cam->SetFieldOfView(85.f);
	UCharacterMovementComponent* M = GetCharacterMovement();
	M->MaxWalkSpeed = DiBo;
	M->MaxStepHeight = 38.f;
	M->JumpZVelocity = 330.f;
	M->BrakingDecelerationWalking = 900.f;
	M->MaxAcceleration = 1100.f;
}

void ANguoiDi::BeginPlay()
{
	Super::BeginPlay();
	if (APlayerController* P0 = Cast<APlayerController>(GetController()))
	{
		// muc mac dinh cho MacBook Air: hieu ung vua phai, dung hinh 67% roi TSR phong len
		for (const TCHAR* L : { TEXT("sg.GlobalIlluminationQuality 2"), TEXT("sg.ReflectionQuality 1"), TEXT("sg.ShadowQuality 2"), TEXT("sg.PostProcessQuality 2"), TEXT("sg.EffectsQuality 1"), TEXT("sg.ShadingQuality 2"), TEXT("sg.AntiAliasingQuality 2"), TEXT("r.ScreenPercentage 75") }) P0->ConsoleCommand(L);
	}
	int32 G0 = 1; FParse::Value(FCommandLine::Get(), TEXT("Gio="), G0); DoiGio(G0);	// mac dinh: chieu
	bThu = FParse::Param(FCommandLine::Get(), TEXT("ThuNghiem"));
	if (APlayerController* PC = Cast<APlayerController>(GetController()))
	{
		PC->SetInputMode(FInputModeGameOnly());
		PC->bShowMouseCursor = false;
	}
}

void ANguoiDi::DoiGio(int32 G)
{
	struct FG { float Cao, Huong, Sang, Nhiet, Troi; };	// goc cao, yaw, lux, do K: sang, chieu, hoang hon
	static const FG B[] = { { -42.f, -155.f, 10.f, 5600.f, 1.7f }, { -38.f, -30.f, 10.f, 5300.f, 1.7f }, { -13.f, -14.f, 8.f, 4000.f, 5.f } };
	Gio = ((G % 3) + 3) % 3;
	for (TActorIterator<ASkyLight> It(GetWorld()); It; ++It) It->GetLightComponent()->SetIntensity(B[Gio].Troi);
	for (TActorIterator<ADirectionalLight> It(GetWorld()); It; ++It)
	{
		It->SetActorRotation(FRotator(B[Gio].Cao, B[Gio].Huong, 0.f));
		It->GetLightComponent()->SetIntensity(B[Gio].Sang);
		It->GetLightComponent()->SetTemperature(B[Gio].Nhiet);
	}
}

void ANguoiDi::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	APlayerController* PC = Cast<APlayerController>(GetController());
	if (!PC) return;
	if (DiThu(DeltaSeconds)) return;
	if (bThu) { ThuNghiem(DeltaSeconds); return; }
	if (PC->WasInputKeyJustPressed(EKeys::T)) DoiGio(Gio + 1);
	float DX = 0.f, DY = 0.f;
	PC->GetInputMouseDelta(DX, DY);
	FRotator R = PC->GetControlRotation();
	R.Yaw += DX * DoNhay * 10.f;
	R.Pitch = FMath::Clamp(FRotator::NormalizeAxis(R.Pitch) + DY * DoNhay * 10.f, -88.f, 88.f);
	R.Roll = 0.f;
	PC->SetControlRotation(R);
	auto K = [PC](const FKey& A, const FKey& B) { return (PC->IsInputKeyDown(A) || PC->IsInputKeyDown(B)) ? 1.f : 0.f; };
	const float F = K(EKeys::W, EKeys::Up) - K(EKeys::S, EKeys::Down);
	const float S = K(EKeys::D, EKeys::Right) - K(EKeys::A, EKeys::Left);
	const FRotationMatrix Y(FRotator(0.f, R.Yaw, 0.f));
	AddMovementInput(Y.GetUnitAxis(EAxis::X), F);
	AddMovementInput(Y.GetUnitAxis(EAxis::Y), S);
	GetCharacterMovement()->MaxWalkSpeed = PC->IsInputKeyDown(EKeys::LeftShift) ? Chay : DiBo;
	if (PC->WasInputKeyJustPressed(EKeys::SpaceBar)) Jump();
	if (PC->WasInputKeyJustReleased(EKeys::SpaceBar)) StopJumping();
	if (PC->WasInputKeyJustPressed(EKeys::F1)) PC->ConsoleCommand(TEXT("stat fps"));
	if (PC->WasInputKeyJustPressed(EKeys::Escape)) PC->ConsoleCommand(TEXT("quit"));
	const float V = GetVelocity().Size2D();
	if (V > 10.f && !GetCharacterMovement()->IsFalling()) NhipBuoc += DeltaSeconds * V * 0.045f;
	Cam->SetRelativeLocation(FVector(0.f, 0.f, 76.f + FMath::Sin(NhipBuoc) * 1.1f));
	if (GetActorLocation().Z < -600.f) SetActorLocation(FVector(-1000.f, -3300.f, 200.f));
}

// -DuongThu=<tep "x y" moi dong>: tu di bo bang luc di that, bao ket cho nao
bool ANguoiDi::DiThu(float Dt)
{
	static TArray<FVector2D> P; static int32 I = -2; static float Cho = 0.f, Tong_ = 0.f;
	if (I == -2)
	{
		I = -1; FString Tep; TArray<FString> Dong;
		if (FParse::Value(FCommandLine::Get(), TEXT("DuongThu="), Tep) && FFileHelper::LoadFileToStringArray(Dong, *Tep))
			for (const FString& S : Dong) { TArray<FString> C; if (S.ParseIntoArrayWS(C) >= 2) P.Add(FVector2D(FCString::Atof(*C[0]) * 100, -FCString::Atof(*C[1]) * 100)); }
	}
	if (P.Num() < 2) return false;
	APlayerController* PC = Cast<APlayerController>(GetController());
	Cho += Dt; Tong_ += Dt;
	if (I == -1) { SetActorLocation(FVector(P[0].X, P[0].Y, 130), false, nullptr, ETeleportType::TeleportPhysics); if (Cho > 4.f) { I = 1; Cho = 0.f; Tong_ = 0.f; } return true; }
	const FVector L = GetActorLocation(); const FVector2D D = P[I] - FVector2D(L.X, L.Y);
	if (D.Size() < 25.f)
	{
		UE_LOG(LogTemp, Warning, TEXT("THU di toi moc %d/%d sau %.1fs, chan z=%.0f"), I, P.Num() - 1, Tong_, L.Z - 86);
		Cho = 0.f; if (++I >= P.Num()) { UE_LOG(LogTemp, Warning, TEXT("THU DI TRON DUONG")); PC->ConsoleCommand(TEXT("quit")); P.Empty(); return true; }
	}
	else if (Cho > 20.f) { UE_LOG(LogTemp, Warning, TEXT("THU KET truoc moc %d, con %.0f cm, tai %.0f %.0f %.0f"), I, D.Size(), L.X, L.Y, L.Z - 86); PC->ConsoleCommand(TEXT("quit")); P.Empty(); return true; }
	PC->SetControlRotation(FVector(D.X, D.Y, 0).Rotation()); AddMovementInput(FVector(D.X, D.Y, 0).GetSafeNormal(), 1.f);
	return true;
}

void ANguoiDi::ThuNghiem(float Dt)
{
	struct FD { FString Ten; FVector Tu; FVector Nhin; };	// met, he ban do (y ve bac)
	static TArray<FD> D = {
		{ TEXT("hiencuong"), FVector(-15.5, 26, 0), FVector(-23, 36, 2.6) },
		{ TEXT("botay"), FVector(-27, 3, 0), FVector(-38, -22, 1.8) },
		{ TEXT("cho"), FVector(128, 39.4, 0), FVector(96, 51, 2.6) },
		{ TEXT("pho"), FVector(-29, 98.2, 0), FVector(-42, 104, 2.2) },
		{ TEXT("dinh"), FVector(-126, 114.3, 0), FVector(-117.6, 124.6, 3.2) },
		{ TEXT("bodong"), FVector(36, -4, 0), FVector(-15, 10, 2) } };
	static bool bDoc = false;	// -DiemThu=<tep>: moi dong "ten x y z nhinx nhiny nhinz", thay danh sach tren
	if (!bDoc)
	{
		bDoc = true; FString Tep; TArray<FString> Dong;
		if (FParse::Value(FCommandLine::Get(), TEXT("DiemThu="), Tep) && FFileHelper::LoadFileToStringArray(Dong, *Tep))
		{
			D.Empty();
			for (const FString& S : Dong) { TArray<FString> C; if (S.ParseIntoArrayWS(C) >= 7) D.Add({ C[0], FVector(FCString::Atof(*C[1]), FCString::Atof(*C[2]), FCString::Atof(*C[3])), FVector(FCString::Atof(*C[4]), FCString::Atof(*C[5]), FCString::Atof(*C[6])) }); }
		}
	}
	APlayerController* PC = Cast<APlayerController>(GetController());
	const int32 LAM_NONG = 240, DO = 180;
	if (Diem < 0 || Khung > LAM_NONG + DO + 20)
	{
		if (++Diem >= D.Num()) { UE_LOG(LogTemp, Warning, TEXT("THU XONG")); PC->ConsoleCommand(TEXT("quit")); return; }
		Khung = 0; Tong = 0.0; Max = 0.0;
		SetActorLocation(FVector(D[Diem].Tu.X * 100, -D[Diem].Tu.Y * 100, 130 + D[Diem].Tu.Z * 100), false, nullptr, ETeleportType::TeleportPhysics);
		GetCharacterMovement()->StopMovementImmediately();
	}
	const FVector N(D[Diem].Nhin.X * 100, -D[Diem].Nhin.Y * 100, D[Diem].Nhin.Z * 100);
	PC->SetControlRotation((N - Cam->GetComponentLocation()).Rotation());
	++Khung;
	if (Khung > LAM_NONG && Khung <= LAM_NONG + DO) { Tong += Dt; Max = FMath::Max(Max, (double)Dt); }
	if (Khung == LAM_NONG + DO) UE_LOG(LogTemp, Warning, TEXT("THU %s fps=%.1f ms=%.1f max=%.1f chan_z=%.0f"), *D[Diem].Ten, DO / Tong, Tong / DO * 1000, Max * 1000, GetActorLocation().Z - 86);
	if (Khung == LAM_NONG + DO + 4) PC->ConsoleCommand(FString::Printf(TEXT("HighResShot 1280x800 filename=\"%s\""), *D[Diem].Ten));
}

ACheDoDiDao::ACheDoDiDao()
{
	DefaultPawnClass = ANguoiDi::StaticClass();
}
