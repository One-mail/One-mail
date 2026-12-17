-- CreateEnum
CREATE TYPE "AnalysisStatus" AS ENUM ('PENDING', 'PROCESSING', 'COMPLETED', 'FAILED');

-- AlterTable
ALTER TABLE "AIAnalysis" ADD COLUMN     "actionRequired" TEXT,
ADD COLUMN     "costUsd" DECIMAL(10,6),
ADD COLUMN     "completionTokens" INTEGER,
ADD COLUMN     "deadlineConfidence" TEXT,
ADD COLUMN     "deadlineText" TEXT,
ADD COLUMN     "eventIsAllDay" BOOLEAN NOT NULL DEFAULT false,
ADD COLUMN     "eventLocation" TEXT,
ADD COLUMN     "fullSummary" TEXT,
ADD COLUMN     "lastError" TEXT,
ADD COLUMN     "modelProvider" TEXT,
ADD COLUMN     "modelVersion" TEXT,
ADD COLUMN     "promptTokens" INTEGER,
ADD COLUMN     "promptVersion" TEXT,
ADD COLUMN     "reasonForAttention" TEXT,
ADD COLUMN     "retryCount" INTEGER NOT NULL DEFAULT 0,
ADD COLUMN     "shortSummary" TEXT,
ADD COLUMN     "status" "AnalysisStatus" NOT NULL DEFAULT 'PENDING',
ADD COLUMN     "type" TEXT,
ADD COLUMN     "userId" TEXT,
ALTER COLUMN "analyzedAt" DROP NOT NULL,
ALTER COLUMN "analyzedAt" DROP DEFAULT;

-- Backfill existing AIAnalysis.userId from Email.userId to guarantee ownership alignment
UPDATE "AIAnalysis"
SET "userId" = "Email"."userId"
FROM "Email"
WHERE "AIAnalysis"."emailId" = "Email"."id"
  AND "AIAnalysis"."userId" IS NULL;

-- Enforce NOT NULL on userId after safe backfill
ALTER TABLE "AIAnalysis" ALTER COLUMN "userId" SET NOT NULL;

-- CreateIndex
CREATE INDEX "AIAnalysis_userId_status_idx" ON "AIAnalysis"("userId", "status");

-- CreateIndex
CREATE INDEX "AIAnalysis_status_idx" ON "AIAnalysis"("status");

-- AddForeignKey
ALTER TABLE "AIAnalysis" ADD CONSTRAINT "AIAnalysis_userId_fkey" FOREIGN KEY ("userId") REFERENCES "User"("id") ON DELETE CASCADE ON UPDATE CASCADE;

