"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { useAuth } from "@/lib/auth";
import api from "@/lib/api";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { formatDate, formatCurrency } from "@/lib/utils";
import toast from "react-hot-toast";

interface Job {
  id: number;
  title: string;
  description: string;
  requirements: string[];
  location: string;
  remote: boolean;
  salary_min: number;
  salary_max: number;
  job_type: string;
  created_at: string;
}

export default function JobDetailPage() {
  const params = useParams();
  const router = useRouter();
  const { user, isAuthenticated } = useAuth();
  const [job, setJob] = useState<Job | null>(null);
  const [loading, setLoading] = useState(true);
  const [applying, setApplying] = useState(false);

  useEffect(() => {
    if (!isAuthenticated) {
      router.push("/login");
      return;
    }
    fetchJob();
  }, [params.id, isAuthenticated]);

  const fetchJob = async () => {
    try {
      const response = await api.get(`/api/jobs/${params.id}`);
      setJob(response.data);
    } catch (error) {
      console.error("Failed to fetch job:", error);
      toast.error("Failed to load job details");
    } finally {
      setLoading(false);
    }
  };

  const handleApply = async () => {
    if (!user || user.role !== "candidate") {
      toast.error("Only candidates can apply");
      return;
    }

    setApplying(true);
    try {
      await api.post("/api/applications", {
        job_id: job?.id,
        cover_letter: "",
      });
      toast.success("Application submitted successfully!");
      router.push("/applications");
    } catch (error: any) {
      toast.error(error.response?.data?.detail || "Failed to submit application");
    } finally {
      setApplying(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-lg">Loading...</div>
      </div>
    );
  }

  if (!job) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-lg">Job not found</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-4xl mx-auto">
        <Card>
          <CardHeader>
            <CardTitle className="text-3xl">{job.title}</CardTitle>
            <div className="mt-4 space-y-2">
              <p className="text-gray-600">
                📍 {job.location} {job.remote && "• 🌐 Remote"}
              </p>
              {job.salary_min && job.salary_max && (
                <p className="text-lg font-semibold text-primary-600">
                  💰 {formatCurrency(job.salary_min)} - {formatCurrency(job.salary_max)}
                </p>
              )}
              <p className="text-gray-600">⏰ {job.job_type}</p>
              <p className="text-sm text-gray-500">Posted {formatDate(job.created_at)}</p>
            </div>
          </CardHeader>
          <CardContent className="space-y-6">
            <div>
              <h3 className="text-xl font-semibold mb-2">Job Description</h3>
              <p className="text-gray-700 whitespace-pre-wrap">{job.description}</p>
            </div>

            {job.requirements && job.requirements.length > 0 && (
              <div>
                <h3 className="text-xl font-semibold mb-2">Requirements</h3>
                <ul className="list-disc list-inside space-y-1">
                  {job.requirements.map((req, index) => (
                    <li key={index} className="text-gray-700">{req}</li>
                  ))}
                </ul>
              </div>
            )}

            {user?.role === "candidate" && (
              <div className="pt-4 border-t">
                <Button onClick={handleApply} disabled={applying} size="lg" className="w-full">
                  {applying ? "Applying..." : "Apply Now"}
                </Button>
              </div>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}

