#include "NguoiDi.h"
#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "InputCoreTypes.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"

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
		for (const TCHAR* L : { TEXT("sg.GlobalIlluminationQuality 2"), TEXT("sg.ReflectionQuality 1"), TEXT("sg.ShadowQuality 2"), TEXT("sg.PostProcessQuality 2"), TEXT("sg.EffectsQuality 1"), TEXT("sg.ShadingQuality 2"), TEXT("sg.AntiAliasingQuality 2"), TEXT("r.ScreenPercentage 67") }) P0->ConsoleCommand(L);
	}
	bThu = FParse::Param(FCommandLine::Get(), TEXT("ThuNghiem"));
	if (APlayerController* PC = Cast<APlayerController>(GetController()))
	{
		PC->SetInputMode(FInputModeGameOnly());
		PC->bShowMouseCursor = false;
	}
}

void ANguoiDi::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	APlayerController* PC = Cast<APlayerController>(GetController());
	if (!PC) return;
	if (bThu) { ThuNghiem(DeltaSeconds); return; }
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

void ANguoiDi::ThuNghiem(float Dt)
{
	struct FD { const TCHAR* Ten; FVector Tu; FVector Nhin; };	// met, he ban do (y ve bac)
	static const FD D[] = {
		{ TEXT("hiencuong"), FVector(-15.5, 26, 0), FVector(-23, 36, 2.6) },
		{ TEXT("botay"), FVector(-27, 3, 0), FVector(-38, -22, 1.8) },
		{ TEXT("cho"), FVector(128, 39.4, 0), FVector(96, 51, 2.6) },
		{ TEXT("pho"), FVector(-29, 98.2, 0), FVector(-42, 104, 2.2) },
		{ TEXT("dinh"), FVector(-126, 114.3, 0), FVector(-117.6, 124.6, 3.2) },
		{ TEXT("bodong"), FVector(36, -4, 0), FVector(-15, 10, 2) } };
	APlayerController* PC = Cast<APlayerController>(GetController());
	const int32 LAM_NONG = 240, DO = 180;
	if (Diem < 0 || Khung > LAM_NONG + DO + 20)
	{
		if (++Diem >= UE_ARRAY_COUNT(D)) { UE_LOG(LogTemp, Warning, TEXT("THU XONG")); PC->ConsoleCommand(TEXT("quit")); return; }
		Khung = 0; Tong = 0.0; Max = 0.0;
		SetActorLocation(FVector(D[Diem].Tu.X * 100, -D[Diem].Tu.Y * 100, 130), false, nullptr, ETeleportType::TeleportPhysics);
		GetCharacterMovement()->StopMovementImmediately();
	}
	const FVector N(D[Diem].Nhin.X * 100, -D[Diem].Nhin.Y * 100, D[Diem].Nhin.Z * 100);
	PC->SetControlRotation((N - Cam->GetComponentLocation()).Rotation());
	++Khung;
	if (Khung > LAM_NONG && Khung <= LAM_NONG + DO) { Tong += Dt; Max = FMath::Max(Max, (double)Dt); }
	if (Khung == LAM_NONG + DO) UE_LOG(LogTemp, Warning, TEXT("THU %s fps=%.1f ms=%.1f max=%.1f chan_z=%.0f"), D[Diem].Ten, DO / Tong, Tong / DO * 1000, Max * 1000, GetActorLocation().Z - 86);
	if (Khung == LAM_NONG + DO + 4) PC->ConsoleCommand(FString::Printf(TEXT("HighResShot 1280x800 filename=\"%s\""), D[Diem].Ten));
}

ACheDoDiDao::ACheDoDiDao()
{
	DefaultPawnClass = ANguoiDi::StaticClass();
}
