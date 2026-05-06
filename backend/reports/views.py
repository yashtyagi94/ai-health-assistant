from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView
from rest_framework.generics import ListAPIView
from rest_framework import status
from .models import Report
from .serializers import ReportSerializer
from .utils import extract_health_metrics, generate_health_explanation, extract_metrics_with_llm, parse_llm_json, clean_metrics, extract_text

class ReportListView(ListAPIView):
    queryset = Report.objects.all().order_by('-uploaded_at')
    serializer_class = ReportSerializer
    
class ReportDetailView(RetrieveAPIView):
    queryset = Report.objects.all().order_by('-uploaded_at')
    serializer_class = ReportSerializer   

class UploadReportView(APIView):
    def post(self, request):
        serializer = ReportSerializer(data = request.data)
        if serializer.is_valid():
            
            report = serializer.save()
            
            file_path = report.file.path
            # extracted_text = extract_text_from_pdf(file_path)
            extracted_text = extract_text(file_path)
            
            metrics = extract_health_metrics(extracted_text)
            
            # explanation = generate_health_explanation(metrics)
            if not metrics:
                llm_output = extract_metrics_with_llm(extracted_text)
                
                parsed_metrics = parse_llm_json(llm_output)
                parsed_metrics = clean_metrics(parsed_metrics)

                explanation = generate_health_explanation(parsed_metrics)

                
                return Response({
                    "message": "Report analyzed (LLM fallback)",
                    "metrics": parsed_metrics,
                    # "llm_metrics": llm_output,
                    "explanation" : explanation,
                })            
            
            
            print("Extracted Text:\n", extracted_text[:500])
            
            return Response({
                "message" : "Report Uploaded",
                "metrics" : metrics[:5],
                "explanation" : explanation,
                "text_preview" : extracted_text[:300]
            }, status = status.HTTP_201_CREATED)
            
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)